"""
FastAPI Backend for Math Animation Learning Platform
Handles topic management, animation rendering, and static file serving
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
from typing import List, Optional, Dict
import subprocess
import os
import json
from pathlib import Path
import hashlib
import asyncio
from datetime import datetime

app = FastAPI(title="Math Animation API", version="1.0.0")

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Paths
BASE_DIR = Path(__file__).parent
SCENES_DIR = BASE_DIR / "manim_scenes"
STATIC_DIR = BASE_DIR / "static"
ANIMATIONS_DIR = STATIC_DIR / "animations"

# Ensure directories exist
ANIMATIONS_DIR.mkdir(parents=True, exist_ok=True)
SCENES_DIR.mkdir(parents=True, exist_ok=True)

# Mount static files
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

# Topics database (in production, use a real database)
TOPICS_FILE = BASE_DIR / "topics.json"


class Topic(BaseModel):
    id: str
    name: str
    description: str
    category: str
    scene_file: str
    scene_class: str
    parameters: Optional[Dict] = None


class RenderRequest(BaseModel):
    topic_id: str
    parameters: Optional[Dict] = None
    quality: str = "medium"  # low, medium, high


class TopicResponse(BaseModel):
    topic: Topic
    video_url: Optional[str] = None
    status: str  # "rendered", "rendering", "pending"


# Load topics from JSON file
def load_topics() -> List[Topic]:
    """Load topics from JSON file"""
    if not TOPICS_FILE.exists():
        return []
    with open(TOPICS_FILE, "r") as f:
        data = json.load(f)
    return [Topic(**item) for item in data]


def save_topics(topics: List[Topic]):
    """Save topics to JSON file"""
    with open(TOPICS_FILE, "w") as f:
        json.dump([topic.dict() for topic in topics], f, indent=2)


def get_animation_path(topic_id: str, quality: str = "medium") -> Path:
    """Get the path to a rendered animation"""
    quality_map = {"low": "480p15", "medium": "720p30", "high": "1080p60"}
    quality_dir = quality_map.get(quality, "720p30")
    return ANIMATIONS_DIR / topic_id / quality_dir / f"{topic_id}.mp4"


def get_manim_output_path(scene_class: str, quality: str = "medium") -> Path:
    """Get the path where Manim outputs the video"""
    quality_map = {"low": "480p15", "medium": "720p30", "high": "1080p60"}
    quality_dir = quality_map.get(quality, "720p30")
    # Manim outputs to media/videos/{scene_class}/{quality}/
    return BASE_DIR.parent / "media" / "videos" / scene_class / quality_dir


def render_manim_animation(
    scene_file: str,
    scene_class: str,
    output_path: Path,
    quality: str = "medium"
) -> bool:
    """
    Render a Manim animation using subprocess
    
    Args:
        scene_file: Name of the Python file containing the scene
        scene_class: Name of the Scene class
        output_path: Where to save the animation
        quality: Rendering quality (low, medium, high)
    
    Returns:
        True if successful, False otherwise
    """
    quality_flags = {
        "low": "-ql",
        "medium": "-qm",
        "high": "-qh"
    }
    quality_flag = quality_flags.get(quality, "-qm")
    
    scene_path = SCENES_DIR / scene_file
    
    if not scene_path.exists():
        raise FileNotFoundError(f"Scene file not found: {scene_path}")
    
    # Create output directory
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Run manim command using python -m manim (more reliable)
    # Try to find the correct Python executable that has Manim installed
    python_exe = os.environ.get("PYTHON_EXECUTABLE")
    
    # Try common Python paths that might have Manim
    if not python_exe:
        possible_paths = [
            r"C:\Users\mdwit\PycharmProjects\Manim\.venv\Scripts\python.exe",  # Virtual env with Manim
            r"C:\Users\mdwit\AppData\Local\Programs\Python\Python312\python.exe",
            "python",
            "python3"
        ]
        for path in possible_paths:
            try:
                # Check if path exists first (for absolute paths)
                if os.path.isabs(path) and not os.path.exists(path):
                    print(f"[RENDER] ✗ Path does not exist: {path}")
                    continue
                
                print(f"[RENDER] Checking Python at: {path}")
                # Check if this Python has manim
                result = subprocess.run(
                    [path, "-m", "manim", "--version"],
                    capture_output=True,
                    text=True,
                    timeout=5,  # Increased timeout
                    check=False  # Don't raise on non-zero exit
                )
                print(f"[RENDER] Return code: {result.returncode}")
                if result.stdout:
                    print(f"[RENDER] Output: {result.stdout.strip()[:100]}")
                if result.returncode == 0:
                    python_exe = path
                    print(f"[RENDER] ✓ Found Python with Manim: {path}")
                    break
                else:
                    print(f"[RENDER] ✗ Python at {path} returned non-zero exit code")
                    if result.stderr:
                        print(f"[RENDER] Error: {result.stderr[:200]}")
            except FileNotFoundError as e:
                print(f"[RENDER] ✗ FileNotFoundError for {path}: {e}")
                continue
            except subprocess.TimeoutExpired:
                print(f"[RENDER] ✗ Timeout checking: {path}")
                continue
            except Exception as e:
                print(f"[RENDER] ✗ Error checking {path}: {type(e).__name__}: {e}")
                import traceback
                print(f"[RENDER] Traceback: {traceback.format_exc()}")
                continue
    
    if not python_exe:
        error_msg = "Could not find Python with Manim installed. Please install Manim or set PYTHON_EXECUTABLE environment variable."
        print(f"[RENDER] ✗✗✗ {error_msg}")
        print(f"[RENDER] Tried paths: {possible_paths}")
        raise RuntimeError(error_msg)
    
    print(f"[RENDER] Using Python executable: {python_exe}")
    
    cmd = [
        python_exe,
        "-m", "manim",
        quality_flag,
        str(scene_path),
        scene_class
    ]
    
    try:
        print(f"[RENDER] Running command: {' '.join(cmd)}")
        print(f"[RENDER] Working directory: {BASE_DIR}")
        print(f"[RENDER] This may take several minutes...")
        
        # Run Manim from the backend directory so media/ is created in the right place
        # Manim creates media/ relative to the current working directory
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=str(BASE_DIR),  # Run from backend/ directory
            timeout=600  # 10 minute timeout (Manim can take a while)
        )
        
        print(f"[RENDER] Manim process finished with return code: {result.returncode}")
        if result.stdout:
            print(f"[RENDER] Manim stdout (last 500 chars):\n{result.stdout[-500:]}")
        if result.stderr:
            print(f"[RENDER] Manim stderr:\n{result.stderr}")
        
        if result.returncode != 0:
            print(f"[RENDER] ✗ Manim failed with return code {result.returncode}")
            print(f"[RENDER] Error output: {result.stderr}")
            return False
        
        # Manim outputs to media/videos/{scene_class}/{quality}/
        # We need to move/copy it to our static directory
        media_path = get_manim_output_path(scene_class, quality)
        print(f"[RENDER] Looking for output in: {media_path}")
        print(f"[RENDER] Path exists: {media_path.exists()}")
        
        # Find the actual output file (Manim creates files with scene class name)
        # Manim outputs relative to the current working directory
        # Try multiple possible locations
        possible_paths = [
            media_path,  # Expected: media/videos/{scene_class}/{quality}/
            BASE_DIR.parent / "media" / "videos" / scene_class / quality_dir,  # From project root
            Path.cwd() / "media" / "videos" / scene_class / quality_dir,  # From current working dir
        ]
        
        mp4_files = []
        for search_path in possible_paths:
            print(f"[RENDER] Searching in: {search_path}")
            if search_path.exists():
                found_files = list(search_path.glob("*.mp4"))
                # Exclude partial movie files
                found_files = [f for f in found_files if "partial_movie" not in str(f)]
                if found_files:
                    mp4_files.extend(found_files)
                    print(f"[RENDER] Found {len(found_files)} mp4 files in {search_path}")
        
        # Also try searching recursively from media directory
        if not mp4_files:
            media_base = BASE_DIR.parent / "media"
            if media_base.exists():
                print(f"[RENDER] Searching recursively in {media_base}")
                all_mp4s = list(media_base.rglob("*.mp4"))
                all_mp4s = [f for f in all_mp4s if "partial_movie" not in str(f) and scene_class in str(f)]
                if all_mp4s:
                    # Sort by modification time, get most recent
                    all_mp4s.sort(key=lambda p: p.stat().st_mtime, reverse=True)
                    mp4_files = [all_mp4s[0]]
                    print(f"[RENDER] Found {len(all_mp4s)} matching files, using most recent: {mp4_files[0]}")
        
        if mp4_files:
            import shutil
            source_file = mp4_files[0]
            print(f"[RENDER] Copying {source_file} to {output_path}")
            output_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_file, output_path)
            print(f"[RENDER] ✓ File copied successfully")
            print(f"[RENDER] Final output file exists: {output_path.exists()}")
            print(f"[RENDER] Output file size: {output_path.stat().st_size / (1024*1024):.2f} MB")
            return True
        else:
            print(f"[RENDER] ✗ No valid mp4 files found after searching all locations")
            print(f"[RENDER] Checked paths: {possible_paths}")
            return False
        
    except subprocess.TimeoutExpired as e:
        print(f"[RENDER] ✗ Manim rendering timed out after 10 minutes")
        print(f"[RENDER] Timeout exception: {e}")
        return False
    except Exception as e:
        print(f"Error rendering animation: {e}")
        return False


@app.get("/")
async def root():
    """Root endpoint - API information"""
    return {
        "message": "Math Animation Platform API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "topics": "/topics",
            "topic_detail": "/topics/{topic_id}",
            "render": "/render (POST)",
            "video": "/topics/{topic_id}/video",
            "docs": "/docs",
            "static": "/static/animations/{topic_id}/{quality}/{filename}"
        },
        "documentation": "/docs",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "scenes_available": len(list(SCENES_DIR.glob("*.py")))
    }


@app.get("/debug/rendering-status")
async def debug_rendering_status():
    """Debug endpoint to check rendering status dictionary"""
    return {
        "rendering_status": _rendering_status,
        "count": len(_rendering_status)
    }


@app.get("/topics", response_model=List[Topic])
async def get_topics():
    """Get all available topics"""
    topics = load_topics()
    return topics


# Track rendering status in memory (in production, use Redis or database)
_rendering_status: Dict[str, str] = {}

@app.get("/topics/{topic_id}", response_model=TopicResponse)
async def get_topic(topic_id: str, quality: str = "medium"):
    """Get a specific topic with its animation status"""
    topics = load_topics()
    topic = next((t for t in topics if t.id == topic_id), None)
    
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    
    # Check in-memory rendering status first (before checking file)
    status_key = f"{topic_id}:{quality}"
    status = "pending"
    if status_key in _rendering_status:
        status = _rendering_status[status_key]
        print(f"[STATUS] ✓ Found {status_key} in _rendering_status: {status}")
        # If status is "failed", clear it and return "pending" so user can retry
        if status == "failed":
            print(f"[STATUS] Status was 'failed', clearing and returning 'pending' for retry")
            del _rendering_status[status_key]
            status = "pending"
    else:
        print(f"[STATUS] ✗ {status_key} not in _rendering_status (keys: {list(_rendering_status.keys())}), defaulting to pending")
    
    # Check if animation exists
    animation_path = get_animation_path(topic_id, quality)
    video_url = None
    
    if animation_path.exists():
        quality_map = {"low": "480p15", "medium": "720p30", "high": "1080p60"}
        quality_dir = quality_map.get(quality, "720p30")
        video_url = f"/static/animations/{topic_id}/{quality_dir}/{topic_id}.mp4"
        status = "rendered"
        # Clear rendering status if rendered
        if status_key in _rendering_status:
            del _rendering_status[status_key]
    
    return TopicResponse(
        topic=topic,
        video_url=video_url,
        status=status
    )


@app.post("/render")
async def render_animation(
    request: RenderRequest,
    background_tasks: BackgroundTasks
):
    """Render an animation (async, returns immediately)"""
    topics = load_topics()
    topic = next((t for t in topics if t.id == request.topic_id), None)
    
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    
    # Check if already rendered
    output_path = get_animation_path(request.topic_id, request.quality)
    if output_path.exists():
        quality_map = {"low": "480p15", "medium": "720p30", "high": "1080p60"}
        quality_dir = quality_map.get(request.quality, "720p30")
        return {
            "status": "already_rendered",
            "video_url": f"/static/animations/{request.topic_id}/{quality_dir}/{request.topic_id}.mp4"
        }
    
    # Mark as rendering in memory BEFORE starting background task
    status_key = f"{request.topic_id}:{request.quality}"
    _rendering_status[status_key] = "rendering"
    print(f"[RENDER] ✓ Marked {status_key} as rendering in _rendering_status")
    print(f"[RENDER] Current _rendering_status keys: {list(_rendering_status.keys())}")
    print(f"[RENDER] Status value: {_rendering_status[status_key]}")
    
    # Capture variables for closure
    topic_id = request.topic_id
    quality = request.quality
    
    # Start rendering in background with error handling
    def render_with_status():
        try:
            print(f"[RENDER] ===== Starting render for {topic_id} at quality {quality} =====")
            print(f"[RENDER] Scene file: {topic.scene_file}, Class: {topic.scene_class}")
            print(f"[RENDER] Output path: {output_path}")
            print(f"[RENDER] Status key: {status_key}")
            print(f"[RENDER] Current status in dict: {_rendering_status.get(status_key, 'NOT FOUND')}")
            print(f"[RENDER] All keys in _rendering_status: {list(_rendering_status.keys())}")
            print(f"[RENDER] Python exe will be detected automatically")
            
            # Verify status is still set before starting
            if status_key not in _rendering_status or _rendering_status[status_key] != "rendering":
                print(f"[RENDER] ⚠ WARNING: Status was not 'rendering' before starting! Current: {_rendering_status.get(status_key)}")
                _rendering_status[status_key] = "rendering"  # Re-set it
                print(f"[RENDER] Re-set status to 'rendering'")
            
            success = render_manim_animation(
                topic.scene_file,
                topic.scene_class,
                output_path,
                quality
            )
            
            if success:
                print(f"[RENDER] ✓✓✓ Completed successfully for {topic_id} ✓✓✓")
                print(f"[RENDER] File should be at: {output_path}")
                print(f"[RENDER] File exists: {output_path.exists()}")
                # Keep status as "rendering" - get_topic will change it to "rendered" when file exists
                # Don't delete from _rendering_status here - let get_topic handle it
                print(f"[RENDER] Status remains 'rendering' until get_topic sees the file")
            else:
                print(f"[RENDER] ✗✗✗ Failed for {topic_id} - render_manim_animation returned False ✗✗✗")
                # Mark as failed after a delay - set to "failed" instead of "pending"
                print(f"[RENDER] Marking status as 'failed' for {status_key}")
                _rendering_status[status_key] = "failed"
                print(f"[RENDER] Status key {status_key} is now: {_rendering_status.get(status_key)}")
        except subprocess.TimeoutExpired as e:
            print(f"[RENDER] ✗✗✗ TIMEOUT during rendering for {topic_id} ✗✗✗")
            print(f"[RENDER] Manim exceeded 10 minute timeout")
            print(f"[RENDER] Timeout exception: {e}")
            _rendering_status[status_key] = "failed"
            print(f"[RENDER] Status key {status_key} is now: failed")
        except Exception as e:
            print(f"[RENDER] ✗✗✗ EXCEPTION during rendering: {e} ✗✗✗")
            import traceback
            traceback.print_exc()
            # Mark as failed on exception
            _rendering_status[status_key] = "failed"
            print(f"[RENDER] Status key {status_key} is now: failed")
    
    background_tasks.add_task(render_with_status)
    print(f"[RENDER] Background task added for {request.topic_id}")
    
    return {
        "status": "rendering",
        "message": "Animation rendering started. Check status via /topics/{id} endpoint."
    }


@app.get("/topics/{topic_id}/video")
async def get_video(topic_id: str, quality: str = "medium"):
    """Serve the video file directly"""
    animation_path = get_animation_path(topic_id, quality)
    
    if not animation_path.exists():
        raise HTTPException(status_code=404, detail="Animation not found. Please render it first.")
    
    return FileResponse(
        animation_path,
        media_type="video/mp4",
        headers={"Accept-Ranges": "bytes"}
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

