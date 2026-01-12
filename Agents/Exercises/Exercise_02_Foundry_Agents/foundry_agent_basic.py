# Exercise 02: Foundry Agent

# Add imports
# TODO: Import asyncio, os, load_dotenv, AzureAIAgentClient, and AzureCliCredential

# TODO: Call load_dotenv()

async def main():
    # TODO: Get project_endpoint and model_deployment_name from environment variables
    
    # TODO: Create AzureCliCredential()
    
    # TODO: Create AzureAIAgentClient with project_endpoint, model_deployment_name, credential, and should_cleanup_agent=False
    
    # TODO: Create agent with name and instructions
    
    query = "What is the capital of France?"
    print(f"Query: {query}")
    
    # TODO: Run agent.run(query) and print result.text
    
if __name__ == "__main__":
    asyncio.run(main())
    
    print("Agent Response:")
    print("-" * 70)
    print(result2.text)
    print("-" * 70)
    
    # ========================================================================
    # EXAMPLE 3: Problem Solving
    # ========================================================================
    
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Problem Solving")
    print("=" * 70)
    
    query3 = "How would you approach learning a new programming language?"
    print(f"Query: {query3}\n")
    
    result3 = await agent.run(query3)
    
    print("Agent Response:")
    print("-" * 70)
    print(result3.text)
    print("-" * 70)
    
    # ========================================================================
    # STEP 5: Understand Persistence
    # ========================================================================
    
    print("\n" + "=" * 70)
    print("✅ AGENT PERSISTENCE INFORMATION")
    print("=" * 70)
    
