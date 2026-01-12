# Exercise 03: Combined Patterns

# Add imports
# TODO: Import asyncio, os, Annotated, load_dotenv
# TODO: Import BaseModel, Field, ai_function, AzureOpenAIChatClient, DefaultAzureCredential

# TODO: Call load_dotenv()

# TODO: Define AnalysisResult model with: summary, key_points, sentiment

async def main():
    # TODO: Get AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_DEPLOYMENT_NAME, AZURE_OPENAI_API_KEY
    
    # TODO: Create AzureOpenAIChatClient
    
    # TODO: Define analyze_sentiment function with @ai_function decorator
    
    # TODO: Create analysis_agent with analyze_sentiment tool
    
    # TODO: Create main_agent that uses analysis_agent.as_tool()
    
    # TODO: Create thread using main_agent.get_new_thread()
    
    text = "Product launch was successful with great customer feedback."
    print(f"Text: {text}\n")
    
    # TODO: Run agent on thread: "Analyze: {text}"
    # TODO: Print result.text
    
    # TODO: Run second query on same thread: "Provide structured summary"
    # TODO: With response_format=AnalysisResult and print result.value
    
if __name__ == "__main__":
    asyncio.run(main())
        print(f"  Sentiment: {analysis.sentiment}")
        print(f"  Key Points: {', '.join(analysis.key_points)}\n")

if __name__ == "__main__":
    asyncio.run(main())
