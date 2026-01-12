import asyncio
import os
from dotenv import load_dotenv

from agent_framework import (
    BaseAgent,
    AgentRunResponse,
    AgentThread,
    ChatMessage
)
from agent_framework.azure import AzureAIAgentClient


# Load environment variables
load_dotenv()


class CustomLLMAgent(BaseAgent):
    """
    Custom Agent:
    - Rule-first
    - LLM-second
    - API Key authentication
    """

    def __init__(self, chat_client: AzureAIAgentClient):
        self.chat_client = chat_client

    async def run(
        self,
        messages,
        *,
        thread: AgentThread | None = None,
        **kwargs
    ) -> AgentRunResponse:

        # Normalize input
        if isinstance(messages, ChatMessage):
            user_text = messages.content
        else:
            user_text = str(messages)

        # Deterministic rules
        if "approve" in user_text.lower():
            return AgentRunResponse(
                text="✅ Approved automatically based on policy rules.",
                thread=thread
            )

        if "salary" in user_text.lower():
            return AgentRunResponse(
                text="❌ Access denied. Sensitive information.",
                thread=thread
            )

        # LLM call (explicit & controlled)
        llm_response = await self.chat_client.complete_chat(
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": user_text}
            ]
        )

        return AgentRunResponse(
            text=llm_response.text,
            thread=thread
        )


async def main():
    chat_client = AzureAIAgentClient(
        endpoint=os.environ["AZURE_AI_ENDPOINT"],
        model_deployment_name=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        api_key=os.environ["AZURE_AI_API_KEY"],
    )

    agent = CustomLLMAgent(chat_client)

    response = await agent.run("Explain what an agent is")
    print(response.text)


if __name__ == "__main__":
    asyncio.run(main())
