import asyncio
import os
from dotenv import load_dotenv
from agent_framework.azure import AzureAIAgentClient
from azure.identity.aio import AzureCliCredential

# Load environment variables from .env file
load_dotenv()

async def main():
    # Load endpoint/model from environment with fallbacks to keep the sample runnable
    project_endpoint = os.getenv("AZURE_AI_PROJECT_ENDPOINT") or "https://demofoundry09821.services.ai.azure.com/api/projects/proj-default"
    model_deployment_name = (
        os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
        or os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME")
        or "gpt-4.1"
    )

    if not project_endpoint:
        raise RuntimeError("Set AZURE_AI_PROJECT_ENDPOINT in your environment or .env file.")

    print("✅ Creating agent...")

    credential = AzureCliCredential()
    client = AzureAIAgentClient(
        project_endpoint=project_endpoint,
        model_deployment_name=model_deployment_name,
        credential=credential,
        # Do not auto-delete the agent so it persists in Foundry
        should_cleanup_agent=False,
    )

    # Create and use the agent - it will persist in Foundry
    agent = client.create_agent(
        name="PersistantAgent",
        instructions="You are a helpful assistant."
    )

    print(f"✅ Agent registered. ID: {agent.id}")

    try:
        result = await agent.run("Hello!")
        print(f"\n📝 Response: {result.text}")
    finally:
        # Ensure credential is cleaned up even if the call fails
        await credential.close()


asyncio.run(main())