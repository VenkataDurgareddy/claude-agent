from enum import Enum
from dataclasses import dataclass
from typing import Dict, Any


class AgentEventType(str, Enum):
    TEXT_DELTA = "text_delta"
    TEXT_COMPLETE = "text_complete"

    TOOL_CALL = "tool_call"
    TOOL_RESULT = "tool_result"

    AGENT_ERROR = "agent_error"


@dataclass
class AgentEvent:
    type: AgentEventType
    data: Dict[str, Any]

    @staticmethod
    def text_delta(text: str):
        return AgentEvent(
            type=AgentEventType.TEXT_DELTA,
            data={"text": text},
        )

    @staticmethod
    def text_complete():
        return AgentEvent(
            type=AgentEventType.TEXT_COMPLETE,
            data={},
        )

    @staticmethod
    def tool_call(name: str, arguments: dict, tool_use_id: str):
        return AgentEvent(
            type=AgentEventType.TOOL_CALL,
            data={
                "name": name,
                "arguments": arguments,
                "tool_use_id": tool_use_id,
            },
        )


    @staticmethod
    def tool_result(name: str, result: str):
        return AgentEvent(
            type=AgentEventType.TOOL_RESULT,
            data={"name": name, "result": result},
        )

    @staticmethod
    def agent_error(message: str):
        return AgentEvent(
            type=AgentEventType.AGENT_ERROR,
            data={"message": message},
        )
