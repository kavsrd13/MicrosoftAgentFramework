# Exercise 01: Streaming Agent

# Add imports
# TODO: Import asyncio, os, load_dotenv, AzureOpenAIChatClient, DefaultAzureCredential

# TODO: Call load_dotenv()

# TODO: Get AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_DEPLOYMENT_NAME, AZURE_OPENAI_API_KEY

# TODO: Create AzureOpenAIChatClient

# TODO: Create agent

async def main():
    query = "Tell me a joke."
    print(f"Query: {query}\n")
    print("Streaming: ", end="", flush=True)
    
    # TODO: Use async for loop with agent.run_stream(query) to print updates
    
    print()

if __name__ == "__main__":
    asyncio.run(main())
# 3. Add visual feedback:
#    - Use ANSI color codes for formatting
#    - Add progress indicators
#    - Create a progress bar for chunk collection
#
# 4. Save to file:
#    - Write streamed responses to a file
#    - Compare file sizes and streaming patterns
#
# 5. Error handling:
#    - Handle streaming interruptions gracefully
#    - Implement retry logic for failed chunks
#
# 6. Multi-query comparison:
#    - Stream multiple queries in sequence
#    - Compare streaming patterns across different query types
#
# ============================================================================
