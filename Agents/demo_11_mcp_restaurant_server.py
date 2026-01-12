"""
Restaurant Agent MCP Server

A standalone MCP server that exposes a restaurant agent with menu tools.

Usage:
    python mcp_restaurant_server.py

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


# Define restaurant function tools
@ai_function(description="Returns the specials from the menu.")
def get_specials() -> str:
    return "Special Soup: Clam Chowder,Special Salad: Cobb Salad,Special Drink: Chai Tea"


@ai_function(description="Returns the price of the menu item.")
def get_item_price(menu_item: Annotated[str, "The name of the menu item."]) -> str:
    return "$9.99"


async def main():
    """Main entry point for the MCP server."""
    
    # Verify required environment variables
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
    
    if not endpoint or not deployment:
        print("Error: Missing required environment variables", file=sys.stderr)
        print("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_DEPLOYMENT_NAME", file=sys.stderr)
        sys.exit(1)
    
    print(f"Starting Restaurant MCP Server...", file=sys.stderr)
    print(f"Endpoint: {endpoint}", file=sys.stderr)
    print(f"Deployment: {deployment}", file=sys.stderr)
    
    # Create Azure OpenAI chat client
    chat_client = AzureOpenAIChatClient(
        endpoint=endpoint,
        deployment_name=deployment,
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        credential=DefaultAzureCredential() if not os.getenv("AZURE_OPENAI_API_KEY") else None,
    )
    
    # Create the restaurant agent
    restaurant_agent = chat_client.create_agent(
        name="RestaurantAgent",
        instructions="Answer questions about the menu.",
        description="Menu assistant with pricing and specials.",
        tools=[get_specials, get_item_price],
    )
    
    # Convert agent to MCP server
    restaurant_server = restaurant_agent.as_mcp_server()
    
    print("Restaurant MCP Server is ready and listening...", file=sys.stderr)
    
    # Run the MCP server over stdio
    async with stdio_server() as (read_stream, write_stream):
        await restaurant_server.run(
            read_stream,
            write_stream,
            restaurant_server.create_initialization_options(),
        )


if __name__ == "__main__":
    asyncio.run(main())
