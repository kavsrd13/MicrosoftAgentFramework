# Microsoft Agent Framework - Tutorial Demonstrations

This repository contains comprehensive demonstration files for teaching Microsoft Agent Framework to software developers. All examples are based on the [official Microsoft documentation](https://learn.microsoft.com/en-us/agent-framework/tutorials/agents/run-agent?pivots=programming-language-python).

## 📋 Table of Contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Demo Files Overview](#demo-files-overview)
- [Getting Started](#getting-started)
- [Authentication Setup](#authentication-setup)
- [Running the Demos](#running-the-demos)
- [Troubleshooting](#troubleshooting)
- [Additional Resources](#additional-resources)

## 🔧 Prerequisites

Before running these demos, ensure you have:

1. **Python 3.10 or later**
   - Download from [python.org](https://www.python.org/downloads/)
   - Verify: `python --version`

2. **Azure OpenAI Service**
   - Azure OpenAI service endpoint configured
   - Deployment created (e.g., GPT-4, GPT-3.5-turbo)
   - API key from Azure Portal

3. **Azure CLI** (Optional - only needed for DefaultAzureCredential)
   - Install from [Microsoft Docs](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
   - Verify: `az --version`

4. **Azure Permissions**
   - User must have **Cognitive Services OpenAI User** or **Cognitive Services OpenAI Contributor** role
   - Assigned to the Azure OpenAI resource

## 📦 Installation

### Step 1: Clone or Download This Repository

```bash
cd AgentLabs
```

### Step 2: Install Required Packages

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install agent-framework --pre
pip install azure-identity
pip install python-dotenv
```

### Step 3: Configure Environment Variables

1. **Copy the example environment file:**

```bash
# Windows PowerShell
Copy-Item .env.example .env

# Linux/Mac
cp .env.example .env
```

2. **Edit `.env` file with your Azure OpenAI credentials:**

Open the `.env` file and fill in your actual values:

```env
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key-here
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4
```

**Where to find these values:**
- **Endpoint**: Azure Portal → Your OpenAI Resource → Keys and Endpoint
- **API Key**: Azure Portal → Your OpenAI Resource → Keys and Endpoint → KEY 1
- **Deployment Name**: Azure Portal → Your OpenAI Resource → Model deployments

⚠️ **Important**: Never commit your `.env` file to version control! It's already in `.gitignore`.

## 📚 Demo Files Overview

### Demo 01: Basic Agent Creation (`demo_01_basic_agent.py`)

**What you'll learn:**
- Creating an Azure OpenAI chat client
- Creating an agent with specific instructions
- Running basic queries
- Understanding the agent response structure

**Key concepts:**
- `AzureOpenAIChatClient`
- `create_agent()` method
- `run()` method for synchronous responses

**Run it:**
```bash
python demo_01_basic_agent.py
```

---

### Demo 02: Streaming Responses (`demo_02_streaming_agent.py`)

**What you'll learn:**
- Using streaming for real-time responses
- Processing streaming updates
- Benefits of streaming for user experience
- Collecting and reconstructing streamed content

**Key concepts:**
- `run_stream()` method
- Async iteration over updates
- Real-time feedback

**Run it:**
```bash
python demo_02_streaming_agent.py
```

---

### Demo 03: ChatMessage and Multimodal Input (`demo_03_chatmessage_agent.py`)

**What you'll learn:**
- Creating structured messages with `ChatMessage`
- Combining text and images (multimodal input)
- Using `TextContent` and `UriContent`
- Understanding message roles

**Key concepts:**
- `ChatMessage` class
- `Role.USER` enum
- `TextContent` for text
- `UriContent` for images/media
- Multimodal AI capabilities

**Run it:**
```bash
python demo_03_chatmessage_agent.py
```

---

### Demo 04: Configuration and Best Practices (`demo_04_configuration.py`)

**What you'll learn:**
- Creating agents with different personalities
- Error handling strategies
- Managing conversation context
- A```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure credentials:**
   ```bash
   # Copy and edit .env file
   Copy-Item .env.example .env
   # Then edit .env with your Azure OpenAI credentials
```bash
python demo_04_configuration.py
```

## 🚀 Getting Started

### Quick Start

1. **Verify prerequisites:**
   ```bash
   python --version  # Should be 3.10+
   az --version      # Should show Azure CLI version
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Authenticate:**
   ```bash
   az login
   ```

4. **Run the first demo:**
   ```bash
   python demo_01_basic_agent.py
   ```

### Expected Output

When you run `demo_01_basic_agent.py`, you should see:

```
============================================================
Demo 01: Basic Agent Creation and Execution
============================================================

Using endpoint: https://your-resource.openai.azure.com/
Using deployment: gpt-4
Step 1: Creating Azure OpenAI chat client...
✓ Chat client created successfully

Step 2: Creating agent with instructions...
✓ Agent 'Joker' created successfully
  Instructions: You are good at telling jokes.

Step 3: Running agent with query...
Query: Tell me a joke about a pirate.

Agent Response:
------------------------------------------------------------
[Agent's joke response here]
------------------------------------------------------------

Demo completed successfully! ✓
```
PI Key with .env File (Used in All Demos)

This is the primary method used in all demonstration files.

1. **Create `.env` file from template:**
   ```bash
   Copy-Item .env.example .env
   ```

2. **Add your credentials to `.env`:**
   ```env
   AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
   AZURE_OPENAI_API_KEY=your-api-key-here
   AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4
   ```

3. **The demos automatically load these variables:**
   ```python
   from dotenv import load_dotenv
   import os
   
   load_dotenv()
   
   chat_client = AzureOpenAIChatClient(
       endpoint=os.getenv('AZURE_OPENAI_ENDPOINT'),
       deployment_name=os.getenv('AZURE_OPENAI_DEPLOYMENT_NAME'),
       api_key=os.getenv('AZURE_OPENAI_API_KEY')
   )
   ```

### Method 2: DefaultAzureCredential (Alternative)

If you prefer not to use API keys, you can use Azure's managed identity:

```python
from azure.identity import DefaultAzureCredential

chat_client = AzureOpenAIChatClient(
    endpoint=os.getenv('AZURE_OPENAI_ENDPOINT'),
    deployment_name=os.getenv('AZURE_OPENAI_DEPLOYMENT_NAME'),
    credential=DefaultAzureCredential()
)
```

This tries multiple authentication methods:
1. Environment variables
2. Managed identity (when running in Azure)
3. Azure CLI (`az login`)
4. Visual Studio Code
5. And more...

### Method 3: Azure CLI (For Testing)

```bash
az login
```

Then modify code to use:
```python
from azure.identity import AzureCliCredential

chat_client = AzureOpenAIChatClient(credential=AzureCliCredential())
# Linux/Mac
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
export AZURE_OPENAI_API_KEY="your-api-key"
```
 or "Invalid API key"

**Solution:**
1. Verify your `.env` file exists in the AgentLabs directory
2. Check that `AZURE_OPENAI_API_KEY` is correct (copy from Azure Portal)
3. Ensure `AZURE_OPENAI_ENDPOINT` ends with a trailing slash
4. Verify the API key hasn't expired or been regenerated

### Issue: "Module not found: agent_framework"

**Solution:**
```bash
pip install agent-framework --pre
```

The `--pre` flag is required as Agent Framework may be in preview.

### Issue: "Module not found: dotenv"

**Solution:**
```bash
pip install python-dotenv
```

Or install all requirements:
```bash
pip install -r requirements.txt
```

### Issue: "No deployment found" or "Model not found"

**Solution:**
- Verify `AZURE_OPENAI_DEPLOYMENT_NAME` in `.env` matches your actual deployment name
- Check the deployment exists in Azure Portal
- Ensure the deployment is in a running state
- Common deployment names: `gpt-4`, `gpt-35-turbo`, `gpt-4-turbo`

### Issue: "Authentication failed"

**Solution:**
1. Ensure you're logged in: `az login`
2. Verify you have the correct role on the Azure OpenAI resource
3. Check that your subscription is active

### Issue: "Module not found: agent_framework"

**Solution:**
```bash
pip install agent-framework --pre
```

The `--pre` flag is required as Agent Framework may be in preview.

### Issue: "No deployment found"

**Solution:**
- Verify your Azure OpenAI deployment exists
- Check the deployment name matches your configuration
- Ensure the deployment is in a running state

### Issue: "Rate limit exceeded"

**Solution:**
- Wait a moment before retrying
- Check your Azure OpenAI quota and pricing tier
- Consider implementing retry logic with exponential backoff

### Issue: Async/Await Errors

**Solution:**
- Ensure you're using Python 3.10+
- All demos use `asyncio.run(main())` properly
- Don't mix sync and async code without proper handling

## 📖 Additional Resources

### OStore credentials in .env** and never commit to version control
3. **Handle errors gracefully** with try-except blocks
4. **Use streaming** for long or real-time responses
5. **Reuse agent instances** instead of creating new ones
6. **Keep instructions clear and specific**
7. **Secure credentials** - use .env locally, Key Vault in production
8. **Test incrementally** starting with simple queries
9. **Monitor costs** and usage in Azure portal
10. **Add .env to .gitignore** (already included in this repo)
### Learning Path

1. **Beginners:** Start with Demo 01 and 02
2. **Intermediate:** Explore Demo 03 for multimodal capabilities
3. **Advanced:** Study Demo 04 for production patterns

### Key Concepts to Master

- **Async/Await:** All agent operations are asynchronous
- **Chat Completion:** Understanding how AI responds to prompts
- **Streaming:** Real-time response generation
- **Multimodal:** Combining text and images
- **Context Management:** Maintaining conversation state

## 🎯 Learning Objectives

By completing these demos, you will:

- ✅ Understand Agent Framework architecture
- ✅ Create and configure agents with custom instructions
- ✅ Use both blocking and streaming response patterns
- ✅ Work with multimodal inputs (text + images)
- ✅ Implement proper error handling
- ✅ Apply authentication best practices
- ✅ Optimize agent performance
- ✅ Build production-ready agent applications

## 💡 Best Practices Summary

1. **Always use async/await** for agent operations
2. **Handle errors gracefully** with try-except blocks
3. **Use streaming** for long or real-time responses
4. **Reuse agent instances** instead of creating new ones
5. **Keep instructions clear and specific**
6. **Secure credentials** using Azure authentication
7. **Test incrementally** starting with simple queries
8. **Monitor costs** and usage in Azure portal

## 🤝 Contributing

Feel free to extend these demos with:
- Additional use cases
- More complex conversation patterns
- Integration with other Azure services
- Custom tools and functions
- Advanced error handling

## 📝 License

These demonstration files are provided as educational resources based on Microsoft's official documentation.

## 🆘 Getting Help

- **Azure Support:** [Azure Support Portal](https://azure.microsoft.com/support/)
- **Documentation Issues:** Report on Microsoft Learn
- **Community:** [Microsoft Q&A](https://learn.microsoft.com/answers/)

---

**Happy Learning! 🚀**

Last Updated: January 2026
