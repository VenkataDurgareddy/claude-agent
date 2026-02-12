from typing import AsyncGenerator, List, Dict, Any
from anthropic import AsyncAnthropic
from agent.events import AgentEvent, AgentEventType


class LLMClient:
    def __init__(self, api_key: str, model: str, temperature: float = 0.7):
        self.client = AsyncAnthropic(api_key=api_key)
        self.model = model
        self.temperature = temperature

    async def stream(
        self,
        messages: List[Dict[str, Any]],
        system_prompt: str,
        tools: List[Dict[str, Any]] | None = None,
    ) -> AsyncGenerator[AgentEvent, None]:

        params = {
            "model": self.model,
            "messages": messages,
            "system": system_prompt,
            "temperature": self.temperature,
            "max_tokens": 4096,
        }

        if tools:
            params["tools"] = tools

        try:
            async with self.client.messages.stream(**params) as stream:

                current_tool = None
                current_tool_id = None
                tool_input_buffer = ""

                async for event in stream:
                    # -----------------------
                    # TEXT STREAMING
                    # -----------------------
                    if event.type == "content_block_delta":
                        if event.delta.type == "text_delta":
                            yield AgentEvent.text_delta(event.delta.text)

                        elif event.delta.type == "input_json":
                            tool_input_buffer += event.delta.partial_json

                    elif event.type == "input_json":
                        # Some SDK versions emit tool JSON as a top-level event.
                        tool_input_buffer += event.partial_json

                    # -----------------------
                    # TOOL START
                    # -----------------------
                    elif event.type == "content_block_start":
                        if event.content_block.type == "tool_use":
                            current_tool = event.content_block.name
                            current_tool_id = event.content_block.id
                            tool_input_buffer = ""

                    # -----------------------
                    # TOOL END
                    # -----------------------
                    elif event.type == "content_block_stop":
                        if current_tool:
                            import json

                            try:
                                arguments = json.loads(tool_input_buffer) if tool_input_buffer else {}
                            except Exception:
                                arguments = {}

                            yield AgentEvent.tool_call(
                                name=current_tool,
                                arguments=arguments,
                                tool_use_id=current_tool_id,
                            )

                            current_tool = None
                            current_tool_id = None
                            tool_input_buffer = ""

                    # -----------------------
                    # MESSAGE END
                    # -----------------------
                    elif event.type == "message_stop":
                        yield AgentEvent.text_complete()

        except Exception as e:
            yield AgentEvent.agent_error(str(e))
