"use client"

import { useEffect, useState } from "react"
import { Navbar } from "@/components/Navbar"
import { TopicCard } from "@/components/TopicCard"
import { getTopics, Topic } from "@/lib/api"
import { Input } from "@/components/ui/input"
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"

const categories = ["all", "calculus", "algebra", "geometry", "trigonometry"]

export default function Home() {
  const [topics, setTopics] = useState<Topic[]>([])
  const [filteredTopics, setFilteredTopics] = useState<Topic[]>([])
  const [searchQuery, setSearchQuery] = useState("")
  const [selectedCategory, setSelectedCategory] = useState("all")
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function fetchTopics() {
      try {
        const data = await getTopics()
        setTopics(data)
        setFilteredTopics(data)
      } catch (error) {
        console.error("Failed to fetch topics:", error)
      } finally {
        setLoading(false)
      }
    }
    fetchTopics()
  }, [])

  useEffect(() => {
    let filtered = topics

    // Filter by category
    if (selectedCategory !== "all") {
      filtered = filtered.filter((topic) => topic.category === selectedCategory)
    }

    // Filter by search query
    if (searchQuery) {
      const query = searchQuery.toLowerCase()
      filtered = filtered.filter(
        (topic) =>
          topic.name.toLowerCase().includes(query) ||
          topic.description.toLowerCase().includes(query)
      )
    }

    setFilteredTopics(filtered)
  }, [searchQuery, selectedCategory, topics])

  const handleSearch = (query: string) => {
    setSearchQuery(query)
  }

  return (
    <div className="min-h-screen bg-background">
      <Navbar onSearch={handleSearch} />
      
      <main className="container mx-auto px-4 py-8">
        <div className="mb-8">
          <h1 className="text-4xl font-bold mb-2">Math Animation Library</h1>
          <p className="text-muted-foreground">
            Explore mathematical concepts through interactive animations
          </p>
        </div>

        <Tabs
          value={selectedCategory}
          onValueChange={setSelectedCategory}
          className="mb-6"
        >
          <TabsList>
            {categories.map((cat) => (
              <TabsTrigger key={cat} value={cat}>
                {cat.charAt(0).toUpperCase() + cat.slice(1)}
              </TabsTrigger>
            ))}
          </TabsList>
        </Tabs>

        {loading ? (
          <div className="text-center py-12">
            <p className="text-muted-foreground">Loading topics...</p>
          </div>
        ) : filteredTopics.length === 0 ? (
          <div className="text-center py-12">
            <p className="text-muted-foreground">No topics found</p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {filteredTopics.map((topic) => (
              <TopicCard key={topic.id} topic={topic} />
            ))}
          </div>
        )}
      </main>
    </div>
  )
}

