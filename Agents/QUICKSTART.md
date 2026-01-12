# Quick Start: Azure AI Foundry + Application Insights

## ✅ What's Ready
- **demo_14_foundry_connect.py** - New demo connecting to Foundry with observability
- **demo_12_observability.py** - Fixed and tested
- **.env** - Already configured with your credentials

## 🎯 What You Have in Azure
Based on your `.env`:
- ✅ Azure AI Foundry endpoint: `https://kvsrd13-1185-resource.services.ai.azure.com/api/projects/kvsrd13-1185`
- ✅ Model deployment: `gpt-4o-mini`
- ✅ Application Insights connection string configured
- ✅ Azure CLI authenticated as: `kvsrd13@outlook.com`

## 📊 View Telemetry in Application Insights

### Portal Steps:
1. Open [Azure Portal](https://portal.azure.com/)
2. Navigate to your Application Insights resource
3. Go to **Investigate** → **Transaction search**
4. Set time range to "Last 30 minutes"
5. You should see:
   - **Traces** from your agent runs
   - **Dependencies** showing calls to Azure OpenAI
   - **Custom Events** from the agent framework

### Alternative: Use Logs
1. In App Insights, go to **Logs**
2. Run this query:
   ```kusto
   traces
   | where timestamp > ago(30m)
   | order by timestamp desc
   ```

## 🚀 Run the Demos

### Option 1: Foundry Quick Start
```powershell
python .\demo_14_foundry_connect.py
```

### Option 2: Original Observability Demo
```powershell
python .\demo_12_observability.py
```

Both scripts:
- ✅ Connect to your Foundry deployment
- ✅ Emit telemetry to Application Insights
- ✅ Use Azure CLI credential (no API keys needed)

## 📝 Key Environment Variables Used
```env
FOUNDRY_ENDPOINT         # Your project endpoint
FOUNDRY_MODEL_NAME       # Deployment name (gpt-4o-mini)
APPLICATIONINSIGHTS_CONNECTION_STRING  # App Insights telemetry
```

## 🔍 What the Observability Shows
When you run either script, Application Insights will capture:
- **Request traces** - Each agent execution
- **Dependency calls** - Calls to Azure OpenAI API
- **Custom dimensions** - Agent name, model, tokens used
- **Performance metrics** - Latency, duration
- **Error tracking** - Any failures or exceptions

## 💡 Next Steps
1. Run one of the demos
2. Wait 2-3 minutes for telemetry to propagate
3. Check Application Insights Transaction search
4. Explore the trace details to see agent execution flow
