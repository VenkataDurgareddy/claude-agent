class ToolRegistry:
    def __init__(self):
        self.tools = {}

    def register(self, tool):
        self.tools[tool.name] = tool

    def schemas(self):
        return [tool.schema() for tool in self.tools.values()]

    async def execute(self, name: str, arguments: dict):
        if name not in self.tools:
            raise ValueError(f"Tool '{name}' not registered")

        tool = self.tools[name]

        if arguments is None:
            arguments = {}

        if not isinstance(arguments, dict):
            raise ValueError(
                f"Tool '{name}' expected dict arguments, got {type(arguments).__name__}"
            )

        # Validate required fields
        schema = tool.schema() or {}
        required = schema.get("input_schema", {}).get("required", [])

        missing = [
            key for key in required
            if key not in arguments or arguments[key] is None
        ]

        if missing:
            return f"Tool '{name}' missing required arguments: {', '.join(missing)}"

        return await tool.run(**arguments)
