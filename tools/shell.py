class ShellTool:
    name = "shell"
    description = "Execute a shell command on the local machine"

    def schema(self):
        return {
            "name": self.name,
            "description": self.description,
            "input_schema": {
                "type": "object",
                "properties": {
                    "command": {
                        "type": "string",
                        "description": "The full shell command to execute (example: 'dir' or 'ls -la')"
                    }
                },
                "required": ["command"]
            }
        }

    async def run(self, command: str):
        import subprocess

        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True
            )

            if result.stdout:
                return result.stdout
            if result.stderr:
                return result.stderr

            return "Command executed successfully."

        except Exception as e:
            return f"Shell error: {str(e)}"
