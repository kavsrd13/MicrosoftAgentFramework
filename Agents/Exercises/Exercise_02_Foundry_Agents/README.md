# Exercise 02: Creating and Registering Agents on Azure AI Foundry

## Overview
In this exercise, you'll learn how to create and register persistent agents on Azure AI Foundry using the Azure AI Agent Client. Unlike Exercise 01 which creates ephemeral agents, these agents persist in Azure AI Foundry and can be accessed, managed, and reused through the portal.

**Estimated Time:** 40 minutes

## Learning Objectives
After completing this exercise, you'll be able to:
- Create an Azure AI Agent Client for Azure AI Foundry
- Register basic agents with custom instructions
- Persist agents in Azure AI Foundry (not just in memory)
- Access agent metadata (ID, name, properties)
- Create advanced agents with function tools and code interpreters
- Execute queries on registered agents
- Understand the lifecycle of foundry agents
- Manage agent registration and persistence

## Prerequisites
- Python 3.8 or higher installed
- Azure CLI installed and configured (`az login`)
- Access to Azure AI Foundry with appropriate permissions
- Azure AI Foundry project created with an LLM deployment (e.g., GPT-4)
- `.env` file with the following variables:
  ```
  AZURE_FOUNDRY_PROJECT_ENDPOINT=https://your-project.services.ai.azure.com/api/projects/proj-default
  AZURE_FOUNDRY_MODEL_DEPLOYMENT=gpt-4.1
  ```


---

## Exercise Structure

This exercise contains two Python scripts:
1. **foundry_agent_basic.py** - Learn basic agent creation and registration
2. **foundry_agent_advanced.py** - Explore advanced features with tools

---

## Part 1: Basic Foundry Agent (foundry_agent_basic.py)

### What You'll Learn
- Creating an Azure AI Agent Client
- Registering agents in Azure AI Foundry
- Accessing agent metadata
- Running queries on registered agents
- Understanding agent persistence



### Key Concepts
- **Azure AI Agent Client**: Interface to Azure AI Foundry for agent management
- **Project Endpoint**: The Foundry project URL where agents are stored
- **Agent Registration**: Persisting the agent in the backend service
- **Agent ID**: Unique identifier for retrieving agents later
- **Persistence**: Agents remain available after script execution

### Architecture Diagram
```
┌─────────────────────────────────────────────┐
│   Your Python Application                   │
│   (foundry_agent_basic.py)                  │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│   AzureAIAgentClient                        │
│   (Communicates with Foundry)               │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│   Azure AI Foundry                          │
│   ├─ Agent Registry                         │
│   ├─ LLM Deployments (gpt-4.1)             │
│   └─ Agent Execution Engine                │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│   Azure OpenAI Services                     │
│   (LLM Backend)                             │
└─────────────────────────────────────────────┘
```

### Running the Script

1. Ensure your `.env` file is in the same directory as the scripts
2. Authenticate with Azure:
   ```bash
   az login
   ```
3. Run the script:
   ```bash
   python foundry_agent_basic.py
   ```

### Expected Output
```
✅ Creating Azure AI Agent Client...
Using project endpoint: https://your-project.services.ai.azure.com/api/projects/proj-default
Using model deployment: gpt-4.1

✅ Registering basic agent in Azure AI Foundry...
✅ Agent registered. ID: agent_xxxxxxxxxxxx
✅ Agent details:
   - Name: BasicAgent
   - ID: agent_xxxxxxxxxxxx
   - Status: Active

📝 Query: What is the capital of France?

Agent Response:
------------------------------------------------------------
The capital of France is Paris, a city renowned for its history,
culture, and architecture. Paris is located in the north-central
part of France along the Seine River...
------------------------------------------------------------

✅ Agent successfully registered and available in Azure AI Foundry portal!
```

### Try It Yourself
Modify the script to:
- Change the agent name and instructions
- Add different queries to test the agent
- Print additional agent properties
- Create multiple agents with different specializations

---

## Part 2: Advanced Foundry Agent (foundry_agent_advanced.py)

### What You'll Learn
- Creating agents with function tools
- Using hosted code interpreter
- Combining multiple tools in a single agent
- Executing complex queries with tools
- Registering advanced agents in Foundry

### Script Overview
The advanced foundry agent script demonstrates:
1. Define custom function tools (e.g., weather, calculations)
2. Create and register an advanced agent with multiple tools
3. Use HostedCodeInterpreterTool for code execution
4. Execute complex queries that require tool usage
5. Verify tool integration in Azure AI Foundry

### Key Concepts
- **Function Tools**: Custom Python functions exposed as tools
- **Code Interpreter**: Ability to execute Python code within the agent
- **Tool Registration**: Adding tools to agents at creation time
- **Tool Invocation**: Agent automatically calls tools when needed
- **Tool Persistence**: Tools are part of the agent definition

### Supported Tools

#### 1. Function Tools
```python
from typing import Annotated
from pydantic import Field

def get_weather(location: Annotated[str, Field(description="...")]) -> str:
    """Get weather for a location"""
    # Implementation
    pass

# Register the function as a tool
tools=[get_weather]
```

#### 2. Code Interpreter
```python
from agent_framework import HostedCodeInterpreterTool

tools=[HostedCodeInterpreterTool()]
```

### Running the Script

1. Ensure your `.env` file is configured
2. Run the script:
   ```bash
   python foundry_agent_advanced.py
   ```

### Expected Output
```
✅ Creating advanced agent with functions and code interpreter...
Using project endpoint: https://your-project.services.ai.azure.com/api/projects/proj-default
Using model deployment: gpt-4.1

✅ Agent registered. ID: agent_yyyyyyyyyyyyyy
✅ Agent persisted in Azure AI Foundry portal
✅ Tools available: Weather Function + Code Interpreter

📝 Query: What's the weather in New York? Also, calculate the sum of squares from 1 to 10.

Agent Response:
------------------------------------------------------------
Based on the available data, the weather in New York is Sunny with a 
high of 25°C (77°F), low of 18°C (64°F), and a 10% chance of rain.

Regarding your second question, I've calculated the sum of squares from 
1 to 10 using the code interpreter. The result is: 385

This is calculated as: 1² + 2² + 3² + ... + 10² = 385
------------------------------------------------------------

✅ Agent with tools successfully registered in Azure AI Foundry!
```

### Try It Yourself
Modify the script to:
- Add more function tools (e.g., currency converter, unit converter)
- Create different function signatures
- Add different queries that use the tools
- Combine multiple tools in interesting ways
- Add error handling for tool execution

---

## Azure AI Foundry Portal Integration

Once your agents are registered, you can:

### 1. View Your Agents
- Go to your Azure AI Foundry project
- Navigate to "Agents" or "Agent Management"
- See all registered agents with their IDs and creation dates

### 2. Monitor Agent Usage
- View execution history
- Check query/response patterns
- Monitor performance metrics

### 3. Edit Agent Properties
- Modify instructions
- Update tools
- Change configurations

### 4. Delete Agents
- Remove agents no longer needed
- Clean up persistent resources

---

## Understanding Persistence

### Ephemeral Agents (Exercise 01)
```python
chat_client = AzureOpenAIChatClient(...)
agent = chat_client.create_agent(...)  # Exists only in memory
# After script ends: Agent is deleted
```

### Persistent Agents (Exercise 02)
```python
client = AzureAIAgentClient(
    should_cleanup_agent=False  # Keep agent after script ends
)
agent = client.create_agent(...)  # Registered in Foundry backend
# After script ends: Agent persists in Foundry, accessible via ID
```

---

## Cleanup and Resource Management

### Automatic Cleanup (Development)
For development/testing, enable auto-cleanup:
```python
client = AzureAIAgentClient(
    ...,
    should_cleanup_agent=True  # Default: auto-delete agents
)
```

### Manual Cleanup (When needed)
```python
# After script runs, manually delete agents from Foundry portal
# Or use the agent client API to delete
```

---

## Troubleshooting

### Common Issues

1. **Error: "Project endpoint not found"**
   - Ensure `.env` file exists with correct endpoint
   - Verify endpoint format: `https://name.services.ai.azure.com/api/projects/proj-default`
   - Check that Azure AI Foundry project exists

2. **Error: "Authentication failed" or "Unauthorized"**
   - Ensure Azure CLI is logged in: `az login`
   - Verify account has access to the Azure AI Foundry project
   - Check user permissions in the project

3. **Error: "Model deployment not found"**
   - Verify the deployment name exists in your project
   - Check deployment is active and available
   - Ensure you have quota in the deployment

4. **Error: "Agent not registering"**
   - Check network connectivity to Foundry
   - Verify endpoint is accessible
   - Review agent configuration
   - Check agent name is unique (within scope)

5. **Tools not working**
   - Verify function signatures are correct
   - Ensure proper type annotations with `Annotated`
   - Check Field descriptions are descriptive
   - Verify Code Interpreter is available in your region

### Debugging Tips

```python
# Enable verbose logging
import logging
logging.basicConfig(level=logging.DEBUG)

# Print agent details
print(f"Agent Name: {agent.name}")
print(f"Agent ID: {agent.id}")
print(f"Agent Instructions: {agent.instructions}")
```

---

## Challenge Exercises

Once you've completed both scripts, try these challenges:

### Challenge 1: Multi-Purpose Agent
Create an agent that combines:
- Weather function tool
- Math calculation capability (code interpreter)
- Custom knowledge base function

### Challenge 2: Production-Ready Agent
Create an agent with:
- Comprehensive error handling
- Logging and monitoring
- Configuration management
- Agent lifecycle management

### Challenge 3: Agent Comparison
Create three agents with different specializations:
- Data Analysis Agent (with code interpreter)
- General QA Agent (with general knowledge)
- Specialized Domain Agent (with domain-specific tools)

Compare their responses to the same questions.

### Challenge 4: Tool Integration
Create custom tools for:
- Database queries
- API calls
- File operations
- Business logic

Register and test these tools with an agent.

### Challenge 5: Error Handling & Resilience
Implement:
- Retry logic for failed agent calls
- Timeout handling
- Graceful degradation when tools fail
- Comprehensive error reporting

---

## Comparison: Basic vs Advanced Foundry Agents

| Feature | Basic | Advanced |
|---------|-------|----------|
| **Custom Instructions** | ✓ | ✓ |
| **Persistent Registration** | ✓ | ✓ |
| **Function Tools** | ✗ | ✓ |
| **Code Interpreter** | ✗ | ✓ |
| **File Access** | ✗ | ✓ |
| **Query Complexity** | Simple | Complex |
| **Tool Invocation** | N/A | Automatic |

---

## Next Steps

After completing this exercise, explore:
- **Advanced Tool Development**: Create specialized tool libraries
- **Multi-Agent Workflows**: Coordinate multiple agents for complex tasks
- **Streaming with Foundry**: Real-time responses from foundry agents
- **Monitoring & Analytics**: Track agent performance and usage
- **Integration Patterns**: Connect foundry agents with external systems

---

## Key Takeaways

✓ Azure AI Foundry enables persistent agent registration
✓ Agents are accessed via unique IDs and remain available after execution
✓ Function tools allow agents to perform specialized tasks
✓ Code interpreters enable dynamic computation
✓ Foundry agents are production-ready and enterprise-scalable
✓ Portal integration provides visibility and management capabilities

---

## Additional Resources

- [Azure AI Foundry Documentation](https://learn.microsoft.com/azure/ai-foundry/)
- [Azure AI Agent Framework Documentation](https://github.com/Azure/agent-framework)
- [Azure OpenAI Documentation](https://learn.microsoft.com/azure/ai-services/openai/)
- [Pydantic Field Documentation](https://docs.pydantic.dev/latest/)

---

## Questions?

If you encounter any issues or have questions:
1. Check the Troubleshooting section above
2. Review the comments in the Python scripts
3. Consult the provided demo files for reference
4. Contact your instructor or teaching assistant

---

**Happy Learning! 🚀**
