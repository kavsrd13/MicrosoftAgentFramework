"""
Support Agent MCP Server

A standalone MCP server that exposes a customer support agent with FAQ and order lookup tools.

Usage:
    python mcp_support_server.py

Prerequisites:
    pip install azure-ai-agent azure-identity azure-ai-inference pydantic python-dotenv anyio mcp

Environment variables (.env file):
    - AZURE_OPENAI_ENDPOINT
    - AZURE_OPENAI_API_KEY (optional if using DefaultAzureCredential)
    - AZURE_OPENAI_DEPLOYMENT_NAME
"""

import os
import sys
import asyncio
from typing import Annotated

from dotenv import load_dotenv
from agent_framework import ai_function
from agent_framework.azure import AzureOpenAIChatClient
from azure.identity import DefaultAzureCredential
from mcp.server.stdio import stdio_server


# Load environment variables
load_dotenv()


# Define support function tools
@ai_function(description="Answer frequently asked questions.")
def answer_faq(question: Annotated[str, "Customer question"]) -> str:
    return "We offer free shipping on orders over $50."


@ai_function(description="Lookup an order status.")
def check_order(order_id: Annotated[str, "Customer order id"]) -> str:
    return f"Order {order_id} is packed and will ship today."


async def main():
    """Main entry point for the MCP server."""
    
    # Verify required environment variables
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
    
    if not endpoint or not deployment:
        print("Error: Missing required environment variables", file=sys.stderr)
        print("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_DEPLOYMENT_NAME", file=sys.stderr)
        sys.exit(1)
    
    print(f"Starting Support MCP Server...", file=sys.stderr)
    print(f"Endpoint: {endpoint}", file=sys.stderr)
    print(f"Deployment: {deployment}", file=sys.stderr)
    
    # Create Azure OpenAI chat client
    chat_client = AzureOpenAIChatClient(
        endpoint=endpoint,
        deployment_name=deployment,
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        credential=DefaultAzureCredential() if not os.getenv("AZURE_OPENAI_API_KEY") else None,
    )
    
    # Create the support agent
    support_agent = chat_client.create_agent(
        name="SupportAgent",
        instructions="You help with FAQs and order status.",
        description="Customer support assistant.",
        tools=[answer_faq, check_order],
    )
    
    # Convert agent to MCP server
    support_server = support_agent.as_mcp_server()
    
    print("Support MCP Server is ready and listening...", file=sys.stderr)
    
    # Run the MCP server over stdio
    async with stdio_server() as (read_stream, write_stream):
        await support_server.run(
            read_stream,
            write_stream,
            support_server.create_initialization_options(),
        )


if __name__ == "__main__":
    asyncio.run(main())
