class WebSearchTool:
    name = "web_search"
    description = "Search the web for information"

    def schema(self):
        return {
            "name": self.name,
            "description": self.description,
            "input_schema": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"},
                },
                "required": ["query"],
            },
        }

    async def run(self, query: str) -> str:
        # Stub – replace with SerpAPI / Tavily / Brave later
        return f"Web search results for: {query}"
