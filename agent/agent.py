from agent.events import AgentEventType
from client.llm_client import LLMClient
from tools.registry import ToolRegistry


class Agent:
    def __init__(self, client: LLMClient, tools: ToolRegistry, system_prompt: str):
        self.client = client
        self.tools = tools
        self.system_prompt = system_prompt

    async def run(self, user_input: str):
        messages = [
            {"role": "user", "content": user_input}
        ]

        while True:
            tool_called = False

            async for event in self.client.stream(
                messages=messages,
                system_prompt=self.system_prompt,
                tools=self.tools.schemas(),
            ):
                yield event

                # ✅ HANDLE TOOL CALL
                if event.type == AgentEventType.TOOL_CALL:
                    tool_called = True

                    tool_name = event.data["name"]
                    arguments = event.data["arguments"]
                    tool_use_id = event.data["tool_use_id"]

                    # 1️⃣ Append assistant tool_use message
                    messages.append({
                        "role": "assistant",
                        "content": [
                            {
                                "type": "tool_use",
                                "id": tool_use_id,
                                "name": tool_name,
                                "input": arguments,
                            }
                        ],
                    })

                    # 2️⃣ Execute tool
                    result = await self.tools.execute(tool_name, arguments)

                    # 3️⃣ Append tool_result message
                    messages.append({
                        "role": "user",
                        "content": [
                            {
                                "type": "tool_result",
                                "tool_use_id": tool_use_id,
                                "content": str(result),
                            }
                        ],
                    })

            if not tool_called:
                break
