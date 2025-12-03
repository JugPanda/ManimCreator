"use client"

import { useEffect, useState } from "react"
import { useParams, useRouter } from "next/navigation"
import { Navbar } from "@/components/Navbar"
import { VideoPlayer } from "@/components/VideoPlayer"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion"
import { Badge } from "@/components/ui/badge"
import { getTopic, renderAnimation, TopicResponse } from "@/lib/api"
import { ArrowLeft, Loader2 } from "lucide-react"
import Link from "next/link"

export default function TopicPage() {
  const params = useParams()
  const router = useRouter()
  const topicId = params.id as string
  
  const [topicData, setTopicData] = useState<TopicResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const [rendering, setRendering] = useState(false)
  const [quality, setQuality] = useState<"low" | "medium" | "high">("medium")

  useEffect(() => {
    async function fetchTopic() {
      try {
        const data = await getTopic(topicId, quality)
        setTopicData(data)
      } catch (error) {
        console.error("Failed to fetch topic:", error)
      } finally {
        setLoading(false)
      }
    }
    fetchTopic()
  }, [topicId, quality])

  const handleRender = async () => {
    console.log("handleRender called!", { topicId, quality })
    setRendering(true)
    try {
      console.log("Calling renderAnimation API...")
      const response = await renderAnimation({
        topic_id: topicId,
        quality: quality,
      })
      console.log("Render response:", response)
      
      // Immediately update status to "rendering" based on API response
      if (response.status === "rendering" || response.status === "already_rendered") {
        console.log("Setting status to rendering immediately")
        const newStatus = response.status === "already_rendered" ? "rendered" : "rendering"
        setTopicData({
          topic: topicData!.topic,
          video_url: response.video_url || null,
          status: newStatus
        })
        // Don't overwrite with pending status - keep rendering status
        if (newStatus === "rendering") {
          console.log("Status set to rendering - will keep it during polling")
        }
      }
      
      // Fetch updated topic status, but don't overwrite "rendering" with "pending"
      console.log("Fetching updated topic status...")
      const initialData = await getTopic(topicId, quality)
      console.log("Initial topic data:", initialData)
      // Only update if status is better (rendered) or same (rendering), not if it's pending
      if (initialData.status === "rendered" || 
          (initialData.status === "rendering" && topicData?.status !== "rendered")) {
        setTopicData(initialData)
      } else if (initialData.status === "pending" && topicData?.status === "rendering") {
        console.log("Backend returned pending but we're rendering - keeping rendering status")
        // Keep rendering status, don't overwrite with pending
      } else {
        setTopicData(initialData)
      }
      
      // Poll for completion
      let pollCount = 0
      let lastKnownStatus = "rendering" // Track the last known good status
      const checkStatus = setInterval(async () => {
        pollCount++
        try {
          const data = await getTopic(topicId, quality)
          console.log(`Poll #${pollCount} - Status:`, data.status)
          
          // Update status, but be smart about it
          if (data.status === "rendered") {
            setTopicData(data)
            clearInterval(checkStatus)
            setRendering(false)
            console.log("✓ Rendering complete!")
          } else if (data.status === "rendering") {
            // Definitely rendering
            setTopicData(data)
            lastKnownStatus = "rendering"
            console.log(`Still rendering... (poll ${pollCount})`)
          } else if (data.status === "pending") {
            // Backend says pending, but we might still be rendering
            if (lastKnownStatus === "rendering" && pollCount < 20) {
              // Keep showing rendering status for a while
              console.log(`Backend says pending but we're still waiting (poll ${pollCount})`)
              // Don't update status - keep showing rendering
            } else if (pollCount > 20) {
              // After 20 polls (60 seconds), assume it failed
              setTopicData(data)
              clearInterval(checkStatus)
              setRendering(false)
              console.error("Rendering appears to have failed after", pollCount, "polls")
              alert("Rendering may have failed. Check backend terminal for [RENDER] logs.")
            }
          }
        } catch (error) {
          console.error("Error polling status:", error)
          // Don't stop on error - might be temporary
          if (pollCount > 10) {
            clearInterval(checkStatus)
            setRendering(false)
          }
        }
      }, 3000) // Check every 3 seconds
      
      // Timeout after 5 minutes
      setTimeout(() => {
        clearInterval(checkStatus)
        setRendering(false)
        console.warn("Rendering timeout after 5 minutes")
      }, 300000)
    } catch (error) {
      console.error("Failed to render:", error)
      setRendering(false)
      alert(`Failed to start rendering: ${error instanceof Error ? error.message : 'Unknown error'}. Check console for details.`)
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-background">
        <Navbar />
        <div className="container mx-auto px-4 py-8">
          <div className="text-center py-12">
            <Loader2 className="h-8 w-8 animate-spin mx-auto mb-4" />
            <p className="text-muted-foreground">Loading topic...</p>
          </div>
        </div>
      </div>
    )
  }

  if (!topicData) {
    return (
      <div className="min-h-screen bg-background">
        <Navbar />
        <div className="container mx-auto px-4 py-8">
          <div className="text-center py-12">
            <p className="text-muted-foreground">Topic not found</p>
            <Button asChild className="mt-4">
              <Link href="/">Go Home</Link>
            </Button>
          </div>
        </div>
      </div>
    )
  }

  const { topic, video_url, status } = topicData

  return (
    <div className="min-h-screen bg-background">
      <Navbar />
      
      <main className="container mx-auto px-4 py-8">
        <Button
          variant="ghost"
          onClick={() => router.back()}
          className="mb-4"
        >
          <ArrowLeft className="mr-2 h-4 w-4" />
          Back
        </Button>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Video Section */}
          <div className="lg:col-span-2">
            <Card>
              <CardHeader>
                <CardTitle>{topic.name}</CardTitle>
                <div className="mt-2">
                  <Badge>{topic.category}</Badge>
                </div>
              </CardHeader>
              <CardContent>
                <VideoPlayer
                  videoUrl={video_url}
                  status={status}
                  onRender={handleRender}
                />
                
                <div className="mt-4">
                  <Tabs value={quality} onValueChange={(v) => setQuality(v as typeof quality)}>
                    <TabsList>
                      <TabsTrigger value="low">Low Quality</TabsTrigger>
                      <TabsTrigger value="medium">Medium Quality</TabsTrigger>
                      <TabsTrigger value="high">High Quality</TabsTrigger>
                    </TabsList>
                  </Tabs>
                </div>
              </CardContent>
            </Card>
          </div>

          {/* Info Section */}
          <div>
            <Card>
              <CardHeader>
                <CardTitle>About This Topic</CardTitle>
              </CardHeader>
              <CardContent>
                <p className="text-sm text-muted-foreground mb-4">
                  {topic.description}
                </p>

                <Accordion type="single" collapsible className="w-full">
                  <AccordionItem value="details">
                    <AccordionTrigger>Details</AccordionTrigger>
                    <AccordionContent>
                      <div className="space-y-2 text-sm">
                        <div>
                          <span className="font-medium">Category:</span>{" "}
                          {topic.category}
                        </div>
                        <div>
                          <span className="font-medium">Status:</span>{" "}
                          <Badge variant="outline">{status}</Badge>
                        </div>
                        {topic.parameters && (
                          <div>
                            <span className="font-medium">Parameters:</span>
                            <pre className="mt-2 p-2 bg-muted rounded text-xs overflow-auto">
                              {JSON.stringify(topic.parameters, null, 2)}
                            </pre>
                          </div>
                        )}
                      </div>
                    </AccordionContent>
                  </AccordionItem>
                </Accordion>
              </CardContent>
            </Card>
          </div>
        </div>
      </main>
    </div>
  )
}

