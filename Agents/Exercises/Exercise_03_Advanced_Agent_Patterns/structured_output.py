# Exercise 03: Structured Output

# Add imports
# TODO: Import asyncio, os, load_dotenv, BaseModel, Field
# TODO: Import AzureOpenAIChatClient, DefaultAzureCredential

# TODO: Call load_dotenv()

# TODO: Define PersonInfo model with fields: name, age, occupation

async def main():
    # TODO: Get AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_DEPLOYMENT_NAME, AZURE_OPENAI_API_KEY
    
    # TODO: Create AzureOpenAIChatClient
    
    # TODO: Create agent
    
    query = "Extract: John Smith, 35 years old, software engineer."
    print(f"Query: {query}\n")
    
    # TODO: Run agent with response_format=PersonInfo
    
    # TODO: If response.value exists, print name, age, occupation
    
if __name__ == "__main__":
    asyncio.run(main())
