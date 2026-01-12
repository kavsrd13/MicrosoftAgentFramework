# Quick Setup Guide for Microsoft Agent Framework Demos

## Step-by-Step Setup (5 minutes)

### 1. Install Python Packages

```powershell
pip install -r requirements.txt
```

### 2. Configure Your Azure OpenAI Credentials

```powershell
# Copy the example file
Copy-Item .env.example .env

# Now edit .env in VS Code or any text editor
code .env
```

### 3. Fill in Your Credentials

Get these values from Azure Portal:

1. Go to [Azure Portal](https://portal.azure.com)
2. Navigate to your Azure OpenAI resource
3. Click on "Keys and Endpoint"

Fill in `.env`:
```env
AZURE_OPENAI_ENDPOINT=https://YOUR-RESOURCE-NAME.openai.azure.com/
AZURE_OPENAI_API_KEY=YOUR-API-KEY-HERE
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4
```

**Note:** Replace:
- `YOUR-RESOURCE-NAME` with your actual resource name
- `YOUR-API-KEY-HERE` with KEY 1 from Azure Portal
- `gpt-4` with your actual deployment name

### 4. Test Your Setup

```powershell
python demo_01_basic_agent.py
```

If you see output like this, you're all set! ✅

```
============================================================
Demo 01: Basic Agent Creation and Execution
============================================================

Step 1: Creating Azure OpenAI chat client...
Using endpoint: https://your-resource.openai.azure.com/
Using deployment: gpt-4
✓ Chat client created successfully
...
```

## Common Issues

### ❌ "No module named 'dotenv'"
**Fix:**
```powershell
pip install python-dotenv
```

### ❌ "Authentication failed"
**Fix:**
- Double-check your API key in `.env`
- Ensure endpoint URL is correct
- Verify deployment name matches exactly

### ❌ "File not found: .env"
**Fix:**
```powershell
# Make sure you're in the AgentLabs directory
cd d:\work\AgentFramework\AgentLabs

# Copy the example file
Copy-Item .env.example .env
```

## Security Reminder ⚠️

- **NEVER** commit your `.env` file to Git
- `.env` is already in `.gitignore`
- API keys are sensitive - treat them like passwords

## Next Steps

1. ✅ Run `demo_01_basic_agent.py` - Learn the basics
2. ✅ Run `demo_02_streaming_agent.py` - See streaming in action
3. ✅ Run `demo_03_chatmessage_agent.py` - Try multimodal inputs
4. ✅ Run `demo_04_configuration.py` - Explore advanced patterns

Happy coding! 🚀
