# Exercise 03: Multi-Turn Conversation

# Add imports
# TODO: Import asyncio, os, load_dotenv, AzureOpenAIChatClient, DefaultAzureCredential

# TODO: Call load_dotenv()

async def main():
    # TODO: Get AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_DEPLOYMENT_NAME, AZURE_OPENAI_API_KEY
    
    # TODO: Create AzureOpenAIChatClient
    
    # TODO: Create agent
    
    # TODO: Create new thread using agent.get_new_thread()
    
    # TODO: Run first query with thread parameter
    result1 = await agent.run("Tell me a joke about a pirate.", thread=thread)
    print(f"Turn 1 - Agent: {result1.text}\n")
    
    # TODO: Run second query with same thread to maintain conversation context
    result2 = await agent.run("Now add emojis and tell it as a pirate.", thread=thread)
    print(f"Turn 2 - Agent: {result2.text}\n")

if __name__ == "__main__":
    asyncio.run(main())
