# Math Animation Backend

FastAPI backend for serving Manim-generated math animations.

## Setup

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Ensure Manim is installed:**
```bash
pip install manim
```

3. **Ensure LaTeX is installed:**
   - Windows: Install MiKTeX from https://miktex.org/download
   - Mac: `brew install mactex` or `brew install basictex`
   - Linux: `sudo apt-get install texlive-full`

## Running the Server

```bash
python main.py
```

Or with uvicorn directly:
```bash
uvicorn main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`

## API Endpoints

### `GET /health`
Health check endpoint.

### `GET /topics`
Get all available topics.

### `GET /topics/{topic_id}`
Get a specific topic with animation status.

**Query Parameters:**
- `quality`: "low", "medium", or "high" (default: "medium")

### `POST /render`
Render an animation.

**Request Body:**
```json
{
  "topic_id": "derivative-x-squared",
  "quality": "medium",
  "parameters": {}
}
```

### `GET /topics/{topic_id}/video`
Serve the video file directly.

## Adding New Topics

1. Create a Manim scene in `manim_scenes/` directory
2. Add the topic to `topics.json`:
```json
{
  "id": "unique-id",
  "name": "Topic Name",
  "description": "Description of the topic",
  "category": "calculus",
  "scene_file": "your_scene.py",
  "scene_class": "YourSceneClass",
  "parameters": {}
}
```

## Creating a New Manim Scene

1. Create a Python file in `manim_scenes/`
2. Define a Scene class that inherits from `manim.Scene`
3. Implement the `construct()` method
4. Example:
```python
from manim import *

class YourSceneClass(Scene):
    def construct(self):
        # Your animation code here
        pass
```

## File Structure

```
backend/
├── main.py              # FastAPI application
├── topics.json          # Topic definitions
├── requirements.txt     # Python dependencies
├── manim_scenes/        # Manim scene files
│   ├── derivative_x_squared.py
│   ├── riemann_sums.py
│   └── ...
└── static/
    └── animations/      # Rendered video files
```

