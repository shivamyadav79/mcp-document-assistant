from typing import Any

from core.openai_chat import OpenAIChat
from mcp_client import MCPClient
from core.tools import ToolManager


class Chat:
    def __init__(
        self, openai_service: OpenAIChat, clients: dict[str, MCPClient]
    ):
        self.openai_service: OpenAIChat = openai_service
        self.clients: dict[str, MCPClient] = clients
        self.messages: list[dict[str, Any]] = []

    async def _process_query(self, query: str):
        self.messages.append({"role": "user", "content": query})

    async def run(
        self,
        query: str,
    ) -> str:
        final_text_response = ""

        await self._process_query(query)

        while True:
            response = self.openai_service.chat(
                messages=self.messages,
                tools=await ToolManager.get_all_tools(self.clients),
            )

            self.messages.append(
                self.openai_service.assistant_message_from_response(response)
            )

            tool_calls = self.openai_service.tool_calls_from_response(response)
            if tool_calls:
                assistant_text = self.openai_service.text_from_response(response)
                if assistant_text:
                    print(assistant_text)

                tool_result_messages = await ToolManager.execute_tool_requests(
                    self.clients, tool_calls
                )
                self.messages.extend(tool_result_messages)
            else:
                final_text_response = self.openai_service.text_from_response(
                    response
                )
                break

        return final_text_response
