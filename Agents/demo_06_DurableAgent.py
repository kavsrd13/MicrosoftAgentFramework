"""
Durable Agent Demo
This demonstrates how to create and manage a durable agent with stateful threads.
Durable agents maintain persistent conversation history that survives across multiple interactions.
"""

import os
from dotenv import load_dotenv
from agent_framework.azure import AzureOpenAIChatClient, AgentFunctionApp
from azure.identity import DefaultAzureCredential

# Load environment variables from .env file
load_dotenv()

# Get Azure OpenAI configuration
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT") or os.getenv("AZURE_AI_PROJECT_ENDPOINT")
deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini")

print(f"✅ Creating Durable Agent...")
print(f"   Endpoint: {endpoint}")
print(f"   Deployment: {deployment_name}")

# Create an Azure OpenAI chat client
chat_client = AzureOpenAIChatClient(
    endpoint=endpoint,
    deployment_name=deployment_name,
    credential=DefaultAzureCredential()
)

# Create a durable agent
# Durable agents maintain persistent threads with conversation history
agent = chat_client.create_agent(
    instructions="""You are a helpful assistant with expertise in:
    - Software development and programming
    - Cloud computing and Azure services
    - Data analysis and Python
    - General knowledge questions
    
    Remember previous messages in the conversation and maintain context throughout the thread.
    Provide detailed, helpful responses.""",
    name="DurableAssistant"
)

# Configure the Azure Functions app to host the durable agent
# This automatically creates HTTP endpoints and manages state persistence
# The app maintains stateful threads with conversation history
app = AgentFunctionApp(agents=[agent])

print(f"✅ Durable Agent created: {agent.name}")
print(f"✅ Agent ID: {agent.id}")
print(f"\n📝 Durable Agent Features:")
print(f"   • Serverless hosting in Azure Functions")
print(f"   • Stateful agent threads with persistent conversation history")
print(f"   • Automatic HTTP endpoints for agent interactions")
print(f"   • Conversation state survives across process restarts")
print(f"\n🚀 When deployed to Azure Functions, the agent will:")
print(f"   • Create HTTP POST endpoint: /api/agents/DurableAssistant/run")
print(f"   • Maintain thread IDs for conversation continuity")
print(f"   • Store conversation history in durable storage")
print(f"   • Support multiple concurrent conversations")
print(f"\n📋 Example API Usage:")
print(f"   1. First request (creates new thread):")
print(f"      curl -X POST https://your-function-app.azurewebsites.net/api/agents/DurableAssistant/run \\")
print(f"        -H 'Content-Type: text/plain' \\")
print(f"        -d 'Tell me about Python programming'")
print(f"")
print(f"   2. Second request (same thread, remembers context):")
print(f"      curl -X POST 'https://your-function-app.azurewebsites.net/api/agents/DurableAssistant/run?thread_id=<THREAD_ID>' \\")
print(f"        -H 'Content-Type: text/plain' \\")
print(f"        -d 'Can you provide an example?'")
print(f"\n✅ To deploy this durable agent:")
print(f"   1. Create an Azure Functions project")
print(f"   2. Copy this file to your functions project")
print(f"   3. Install: pip install azure-identity agent-framework-azurefunctions --pre")
print(f"   4. Deploy to Azure Functions (Flex Consumption plan recommended)")
