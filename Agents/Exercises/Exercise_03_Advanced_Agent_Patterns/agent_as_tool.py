# Exercise 03: Agent as Tool

# Add imports
# TODO: Import asyncio, os, Annotated, load_dotenv
# TODO: Import ai_function, AzureOpenAIChatClient, DefaultAzureCredential, Field

# TODO: Call load_dotenv()

async def main():
    # TODO: Get AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_DEPLOYMENT_NAME, AZURE_OPENAI_API_KEY
    
    # TODO: Create AzureOpenAIChatClient
    
    # TODO: Define get_weather function with @ai_function decorator
    # TODO: Function should take location parameter and return weather string
    
    # TODO: Create weather_agent with get_weather tool
    
    # TODO: Create coordinator_agent that uses weather_agent.as_tool()
    
    query = "What's the weather in Amsterdam?"
    print(f"Query: {query}\n")
    
    # TODO: Run coordinator_agent.run(query) and print result.text
    
if __name__ == "__main__":
    asyncio.run(main())
