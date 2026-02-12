from pathlib import Path


class ReadFileTool:
    name = "read_file"
    description = "Read the contents of a text file from disk"

    def schema(self):
        return {
            "name": self.name,
            "description": self.description,
            "input_schema": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Relative path to a TEXT file (example: 'main.py')"
                    }
                },
                "required": ["path"]
            }
        }

    async def run(self, path: str):
        try:
            file_path = Path(path)

            if not file_path.exists():
                return f"File not found: {path}"

            if not file_path.is_file():
                return f"Not a file: {path}"

            # 🚨 Block large or binary files
            if file_path.stat().st_size > 500_000:
                return "File too large to read."

            try:
                return file_path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                return "Cannot read file: Not a UTF-8 text file (binary detected)."

        except Exception as e:
            return f"Read error: {str(e)}"
