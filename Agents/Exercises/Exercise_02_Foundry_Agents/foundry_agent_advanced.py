# Exercise 02: Advanced Foundry Agent with Tools

# Add imports
# TODO: Import asyncio, os, Annotated, load_dotenv
# TODO: Import AzureAIAgentClient, HostedCodeInterpreterTool, AzureCliCredential, Field

# TODO: Call load_dotenv()

def get_weather(
    location: Annotated[str, Field(description="Location name")],
) -> str:
    """Get weather for a location."""
    # TODO: Return weather data for the location
    pass

async def main():
    # TODO: Get environment variables
    
    # TODO: Create credential
    
    # TODO: Create AzureAIAgentClient
    
    # TODO: Create agent with get_weather and HostedCodeInterpreterTool
    
    query = "What's the weather in New York?"
    print(f"Query: {query}")
    
    # TODO: Run agent.run(query) and print result.text
    
if __name__ == "__main__":
    asyncio.run(main())
       