from pathlib import Path


class WriteFileTool:
    name = "write_file"
    description = "Write content to a file (overwrites if exists)"

    def schema(self):
        return {
            "name": self.name,
            "description": self.description,
            "input_schema": {
                "type": "object",
                "properties": {
                    "path": {"type": "string"},
                    "content": {"type": "string"},
                },
                "required": ["path", "content"],
            },
        }

    async def run(self, path: str, content: str) -> str:
        Path(path).write_text(content, encoding="utf-8")
        return f"File written successfully: {path}"
