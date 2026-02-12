from pathlib import Path


class EditFileTool:
    name = "edit_file"
    description = "Edit a file by replacing old text with new text"

    def schema(self):
        return {
            "name": self.name,
            "description": self.description,
            "input_schema": {
                "type": "object",
                "properties": {
                    "path": {"type": "string"},
                    "old_text": {"type": "string"},
                    "new_text": {"type": "string"},
                },
                "required": ["path", "old_text", "new_text"],
            },
        }

    async def run(self, path: str, old_text: str, new_text: str) -> str:
        p = Path(path)

        if not p.exists():
            return f"File not found: {path}"

        content = p.read_text(encoding="utf-8")

        if old_text not in content:
            return "Old text not found in file."

        p.write_text(content.replace(old_text, new_text), encoding="utf-8")
        return f"File edited successfully: {path}"
