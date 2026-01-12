import asyncio
import os
from typing import Annotated
from dotenv import load_dotenv
from agent_framework.azure import AzureAIAgentClient
from agent_framework import HostedCodeInterpreterTool
from azure.identity.aio import AzureCliCredential
from pydantic import Field

# Load environment variables from .env file
load_dotenv()

def get_weather(
    location: Annotated[str, Field(description="The location to get the weather for.")],
) -> str:
    """Get the weather for a given location."""
    # Return a more detailed weather response
    weather_data = {
        "New York": "Sunny with a high of 25°C (77°F), low of 18°C (64°F), 10% chance of rain",
        "Seattle": "Cloudy with a high of 18°C (64°F), low of 12°C (54°F), 30% chance of rain",
        "Los Angeles": "Sunny with a high of 28°C (82°F), low of 20°C (68°F), 5% chance of rain",
    }
    return weather_data.get(location, f"The weather in {location} is sunny with a high of 25°C.")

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

    print("Creating advanced agent with functions and code interpreter...")

    credential = AzureCliCredential()
    client = AzureAIAgentClient(
        project_endpoint=project_endpoint,
        model_deployment_name=model_deployment_name,
        credential=credential,
        # Do not auto-delete the agent so it persists in Foundry
        should_cleanup_agent=False,
    )

    # Create an advanced agent with multiple tools
    agent = client.create_agent(
        name="MyfirstAgent",
        instructions=(
            "You are a helpful assistant with access to weather information and a code interpreter. "
            "You can execute Python code to perform calculations and data analysis, "
            "and you can provide weather information for locations."
        ),
        tools=[get_weather, HostedCodeInterpreterTool()],
    )

    print(f"✅ Agent registered. ID: {agent.id}")
    print("✅ Agent persisted in Azure AI Foundry portal")
    print("✅ Tools available: Weather Function + Code Interpreter")

    try:
        result = await agent.run("What's the weather in New York? Also, calculate the sum of squares from 1 to 10.")
        print(f"\n📝 Response: {result.text}")
    finally:
        # Ensure credential is cleaned up even if the call fails
        await credential.close()

asyncio.run(main())
