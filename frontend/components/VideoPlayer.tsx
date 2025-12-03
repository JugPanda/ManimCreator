"use client"

import { useState, useRef, useEffect } from "react"
import { Button } from "@/components/ui/button"
import { Play, Pause, Loader2 } from "lucide-react"
import { Progress } from "@/components/ui/progress"

interface VideoPlayerProps {
  videoUrl: string | null
  status: "rendered" | "rendering" | "pending"
  onRender?: () => void
}

export function VideoPlayer({ videoUrl, status, onRender }: VideoPlayerProps) {
  const videoRef = useRef<HTMLVideoElement>(null)
  const [isPlaying, setIsPlaying] = useState(false)
  const [isLoading, setIsLoading] = useState(false)
  const [renderProgress, setRenderProgress] = useState(0)
  const [renderTime, setRenderTime] = useState(0)

  useEffect(() => {
    if (videoRef.current && videoUrl) {
      setIsLoading(true)
      videoRef.current.load()
    }
  }, [videoUrl])

  // Progress simulation for rendering
  useEffect(() => {
    if (status === "rendering") {
      setRenderProgress(0)
      setRenderTime(0)
      
      // Progress bar updates every 500ms for smooth animation
      const progressInterval = setInterval(() => {
        setRenderProgress((prev) => {
          // Start fast, slow down as it approaches completion
          if (prev < 20) return prev + 2
          if (prev < 50) return prev + 1.5
          if (prev < 80) return prev + 1
          if (prev < 95) return prev + 0.5
          return Math.min(prev + 0.2, 98) // Cap at 98% until actually done
        })
      }, 500) // Update progress every 500ms
      
      // Time counter updates every 1 second (actual seconds)
      const timeInterval = setInterval(() => {
        setRenderTime((prev) => prev + 1)
      }, 1000) // Update time every 1 second

      return () => {
        clearInterval(progressInterval)
        clearInterval(timeInterval)
      }
    } else {
      setRenderProgress(0)
      setRenderTime(0)
    }
  }, [status])

  const handlePlayPause = () => {
    if (videoRef.current) {
      if (isPlaying) {
        videoRef.current.pause()
      } else {
        videoRef.current.play()
      }
      setIsPlaying(!isPlaying)
    }
  }

  if (status === "pending" || status === "rendering") {
    return (
      <div className="w-full aspect-video bg-gradient-to-br from-muted to-muted/50 rounded-lg flex items-center justify-center border-2 border-dashed border-primary/20">
        <div className="text-center space-y-6 w-full max-w-md px-6">
          {status === "rendering" ? (
            <>
              <div className="relative">
                <Loader2 className="h-16 w-16 animate-spin mx-auto text-primary" />
                <div className="absolute inset-0 flex items-center justify-center">
                  <span className="text-2xl font-bold text-primary">
                    {Math.round(renderProgress)}%
                  </span>
                </div>
              </div>
              
              <div className="space-y-2">
                <p className="text-lg font-semibold text-foreground">
                  Rendering animation...
                </p>
                <p className="text-sm text-muted-foreground">
                  Generating your math animation
                </p>
              </div>

              {/* Progress Bar */}
              <div className="space-y-2">
                <Progress 
                  value={renderProgress} 
                  className="h-3 w-full"
                />
                <div className="flex justify-between text-xs text-muted-foreground">
                  <span>Progress: {Math.round(renderProgress)}%</span>
                  <span>Time: {renderTime}s</span>
                </div>
              </div>

              {/* Estimated time */}
              <div className="pt-2">
                <p className="text-xs text-muted-foreground">
                  {renderTime < 10 
                    ? "Initializing render..." 
                    : renderTime < 30
                    ? "Processing frames..."
                    : renderTime < 60
                    ? "Almost done..."
                    : "Finalizing animation..."}
                </p>
              </div>
            </>
          ) : (
            <>
              <div className="space-y-4">
                <div className="h-20 w-20 mx-auto rounded-full bg-muted flex items-center justify-center">
                  <Play className="h-10 w-10 text-muted-foreground" />
                </div>
                <div>
                  <p className="text-lg font-medium text-foreground mb-1">
                    Animation not yet rendered
                  </p>
                  <p className="text-sm text-muted-foreground">
                    Click below to generate the animation
                  </p>
                </div>
                <Button 
                  onClick={(e) => {
                    e.preventDefault();
                    console.log("Render button clicked!");
                    if (onRender) {
                      console.log("Calling onRender...");
                      onRender();
                    } else {
                      console.error("onRender is not defined!");
                    }
                  }} 
                  disabled={isLoading}
                  size="lg"
                  className="w-full"
                  type="button"
                >
                  {isLoading ? (
                    <>
                      <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                      Starting...
                    </>
                  ) : (
                    <>
                      <Play className="mr-2 h-4 w-4" />
                      Render Animation
                    </>
                  )}
                </Button>
              </div>
            </>
          )}
        </div>
      </div>
    )
  }

  if (!videoUrl) {
    return (
      <div className="w-full aspect-video bg-muted rounded-lg flex items-center justify-center">
        <p className="text-muted-foreground">Video not available</p>
      </div>
    )
  }

  return (
    <div className="w-full aspect-video bg-black rounded-lg overflow-hidden relative group">
      <video
        ref={videoRef}
        className="w-full h-full"
        onLoadedData={() => setIsLoading(false)}
        onPlay={() => setIsPlaying(true)}
        onPause={() => setIsPlaying(false)}
        onEnded={() => setIsPlaying(false)}
        controls
      >
        <source src={videoUrl} type="video/mp4" />
        Your browser does not support the video tag.
      </video>
      
      {isLoading && (
        <div className="absolute inset-0 flex items-center justify-center bg-black/50">
          <Loader2 className="h-8 w-8 animate-spin text-white" />
        </div>
      )}
    </div>
  )
}

