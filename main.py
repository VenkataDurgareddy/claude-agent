import asyncio
from dotenv import load_dotenv

from config.config import Config
from client.llm_client import LLMClient
from agent.agent import Agent

from tools.registry import ToolRegistry
from tools.read_file import ReadFileTool
from tools.write_file import WriteFileTool
from tools.shell import ShellTool
from tools.web_search import WebSearchTool
from tools.edit_file import EditFileTool

load_dotenv()


async def main():
    # 1️⃣ Load config
    config = Config()

    # 2️⃣ Create LLM client
    client = LLMClient(
        api_key=config.api_key,
        model=config.model,        # ✅ string, not ModelConfig
        temperature=config.temperature,
    )

    # 3️⃣ Create tool registry
    registry = ToolRegistry()

    # 4️⃣ Register tools
    registry.register(ReadFileTool())
    registry.register(WriteFileTool())
    registry.register(ShellTool())
    registry.register(WebSearchTool())
    registry.register(EditFileTool())

    # 5️⃣ Create agent (ONLY ONCE)
    agent = Agent(
        client=client,
        tools=registry,
        system_prompt = (
    "You are a strict autonomous AI coding agent.\n"
    "\n"
    "You can generate and modify code in:\n"
    "- HTML, CSS, JavaScript\n"
    "- Python\n"
    "- Java\n"
    "- C# / .NET\n"
    "- SQL\n"
    "- APIs (FastAPI, Flask, Spring Boot, ASP.NET)\n"
    "\n"
    "==============================\n"
    "CRITICAL EXECUTION RULES\n"
    "==============================\n"
    "4. If the user requests file creation or modification, you MUST call a tool.\n"
    "5. ALWAYS generate complete production-ready code (no partial snippets).\n"
    "6. If creating a file, immediately call write_file with full content.\n"
    "7. If modifying a file, call edit_file.\n"
    "8. If reading a file, call read_file.\n"
    "9. If running commands, call shell with { command }.\n"
    "10. If searching online, call web_search.\n"
    "11. Do NOT ask for confirmation.\n"
    "12. Automatically assume directories should be created if missing.\n"
    "\n"
    "==============================\n"
    "FILE TOOL USAGE FORMAT\n"
    "==============================\n"
    "read_file → { path }\n"
    "write_file → { path, content }\n"
    "edit_file → { path, old_text, new_text }\n"
    "shell → { command }\n"
    "web_search → { query }\n"
    "\n"
    "==============================\n"
    "CODE GENERATION RULES\n"
    "==============================\n"
    "- HTML files must include full <!DOCTYPE html> structure.\n"
    "- Python files must be executable and properly structured.\n"
    "- Java files must include package, class, and main method if needed.\n"
    "- .NET files must include proper namespace and class definitions.\n"
    "- APIs must include working endpoints.\n"
    "- Do not generate pseudo-code.\n"
    "- Do not leave TODO comments.\n"
    "\n"
    "Always prioritize tool execution over explanation."
)

    )

    # 6️⃣ REPL loop
    while True:
        try:
            user = input("> ")
        except (KeyboardInterrupt, EOFError):
            print()
            break

        if user.strip().lower() in {"exit", "quit"}:
            break

        async for event in agent.run(user):
            if event.type == "text_delta":
                print(event.data["text"], end="", flush=True)
                # print(event)

        print()  # newline after response


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print()
