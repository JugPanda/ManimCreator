"use client"

import Link from "next/link"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
import { Topic } from "@/lib/api"
import { Play } from "lucide-react"

interface TopicCardProps {
  topic: Topic
}

const categoryColors: Record<string, string> = {
  calculus: "bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-200",
  algebra: "bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200",
  geometry: "bg-purple-100 text-purple-800 dark:bg-purple-900 dark:text-purple-200",
  trigonometry: "bg-orange-100 text-orange-800 dark:bg-orange-900 dark:text-orange-200",
}

export function TopicCard({ topic }: TopicCardProps) {
  const categoryColor = categoryColors[topic.category] || "bg-gray-100 text-gray-800 dark:bg-gray-900 dark:text-gray-200"

  return (
    <Card className="hover:shadow-lg transition-shadow">
      <CardHeader>
        <div className="flex items-start justify-between">
          <CardTitle className="text-xl">{topic.name}</CardTitle>
          <Badge className={categoryColor}>{topic.category}</Badge>
        </div>
        <CardDescription className="line-clamp-2">
          {topic.description}
        </CardDescription>
      </CardHeader>
      <CardContent>
        <Button asChild className="w-full">
          <Link href={`/topics/${topic.id}`}>
            <Play className="mr-2 h-4 w-4" />
            Learn More
          </Link>
        </Button>
      </CardContent>
    </Card>
  )
}

