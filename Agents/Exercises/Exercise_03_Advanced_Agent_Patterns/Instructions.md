# Exercise 03: Advanced Agent Patterns

## Overview
Learn advanced patterns: multi-turn conversations with threads, structured output with Pydantic, and agent composition.

**Estimated Time:** 60 minutes

---

## Prerequisites

- Python 3.8+
- Azure OpenAI endpoint configured
- `.env` file with:
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_KEY`

---

## Task 1: Multi-Turn Conversations with Threads

### Step 1: Open multi_turn_conversation.py

The file has TODO comments. Complete it by adding code from the steps below.

### Step 2: Add imports

Under `# Add imports`, add:

```python
import asyncio
import os
from dotenv import load_dotenv
from agent_framework.azure import AzureOpenAIChatClient
from azure.identity import DefaultAzureCredential
```

Under `# TODO: Call load_dotenv()`, add:

```python
load_dotenv()
```

### Step 3: Create client and agent

Under `# TODO: Create AzureOpenAIChatClient...`, add:

```python
chat_client = AzureOpenAIChatClient(
    endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    credential=DefaultAzureCredential() if not os.getenv("AZURE_OPENAI_API_KEY") else None,
)

agent = chat_client.create_agent(
    name="MultiTurnAgent",
    instructions="You are a helpful assistant that can engage in multi-turn conversations."
)
```

### Step 4: Create thread and run conversation

Under `# TODO: Create a new thread...`, add:

```python
thread = agent.get_new_thread()
```

Under `# TODO: Run agent with first query...`, add:

```python
result1 = await agent.run("Tell me a joke about a pirate.", thread=thread)
print(f"Turn 1: {result1.text}\n")

result2 = await agent.run("Now add emojis to that joke.", thread=thread)
print(f"Turn 2: {result2.text}\n")
```

### Step 5: Run the script

```bash
python multi_turn_conversation.py
```

**Expected Output:**
```
Turn 1: [Pirate joke]
Turn 2: [Same joke with emojis - agent remembers context!]
```

**Key Concepts:**
- `get_new_thread()` creates conversation state
- Passing `thread` parameter maintains context across turns
- Agent remembers previous messages in the thread

---

## Task 2: Structured Output with Pydantic

### Step 1: Open structured_output.py

### Step 2: Add imports

Under `# Add imports`, add:

```python
import asyncio
import os
from typing import List
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from agent_framework import AgentRunResponse
from agent_framework.azure import AzureOpenAIChatClient
from azure.identity import DefaultAzureCredential

load_dotenv()
```

### Step 3: Define Pydantic model

The PersonInfo model is already defined:

```python
class PersonInfo(BaseModel):
    name: str | None = None
    age: int | None = None
    occupation: str | None = None
```

### Step 4: Create agent and extract structured data

Under `# TODO: Create client and agent...`, add:

```python
chat_client = AzureOpenAIChatClient(
    endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    credential=DefaultAzureCredential() if not os.getenv("AZURE_OPENAI_API_KEY") else None,
)

agent = chat_client.create_agent(
    name="ExtractorAgent",
    instructions="You extract structured information from text."
)
```

### Step 5: Run with response_format

Under `# TODO: Run with response_format...`, add:

```python
query = "John Smith is a 35-year-old software engineer."
response = await agent.run(query, response_format=PersonInfo)

if response.value:
    person = response.value
    print(f"Name: {person.name}")
    print(f"Age: {person.age}")
    print(f"Occupation: {person.occupation}")
```

### Step 6: Run the script

```bash
python structured_output.py
```

**Expected Output:**
```
Name: John Smith
Age: 35
Occupation: software engineer
```

**Key Concepts:**
- Pydantic models define structure
- `response_format=PersonInfo` extracts structured data
- `response.value` contains the Pydantic model instance

---

## Task 3: Agent as Function Tool

### Step 1: Open agent_as_tool.py

### Step 2: Add imports

Under `# Add imports`, add:

```python
import asyncio
import os
from typing import Annotated
from dotenv import load_dotenv
from pydantic import Field
from agent_framework import ai_function
from agent_framework.azure import AzureOpenAIChatClient
from azure.identity import DefaultAzureCredential

load_dotenv()
```

### Step 3: Create specialized weather agent

Under `# TODO: Create weather function and agent...`, add:

```python
@ai_function(description="Get the weather for a given location.")
def get_weather(
    location: Annotated[str, Field(description="The location")]
) -> str:
    return f"The weather in {location} is cloudy with a high of 15°C."

chat_client = AzureOpenAIChatClient(
    endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    credential=DefaultAzureCredential() if not os.getenv("AZURE_OPENAI_API_KEY") else None,
)

weather_agent = chat_client.create_agent(
    name="WeatherAgent",
    instructions="You answer questions about the weather.",
    description="Weather information agent.",
    tools=[get_weather]
)
```

### Step 4: Use agent as tool in main agent

Under `# TODO: Create main agent using weather agent as tool...`, add:

```python
main_agent = chat_client.create_agent(
    instructions="You are a helpful assistant who responds in French.",
    tools=weather_agent.as_tool()
)
```

### Step 5: Test the coordinator

Under `# TODO: Run query...`, add:

```python
query = "What is the weather like in Amsterdam?"
result = await main_agent.run(query)
print(f"Response: {result.text}")
```

### Step 6: Run the script

```bash
python agent_as_tool.py
```

**Expected Output:**
```
Response: Le temps à Amsterdam est nuageux avec une température maximale de 15°C.
```

**Key Concepts:**
- `as_tool()` converts agent to a tool
- Main agent can use specialized agents
- Weather data comes from WeatherAgent, response in French from MainAgent

---

## Task 4: Combined Patterns (Optional)

### Step 1: Open combined_patterns.py

This script combines all three patterns:
- Multi-turn conversation with threads
- Structured output
- Agent as tool

Follow similar steps as above to complete the TODOs.

### Step 2: Run the script

```bash
python combined_patterns.py
```

---

## Summary

✓ **Multi-Turn Conversations**: Maintain context with threads  
✓ **Structured Output**: Extract data with Pydantic models  
✓ **Agent Composition**: Use agents as tools for other agents  
✓ **Combined Patterns**: Build complex workflows

---

## Key Learning Points

| Pattern | Method | Use Case |
|---------|--------|----------|
| Multi-Turn | `get_new_thread()` | Conversations with context |
| Structured Output | `response_format=Model` | Data extraction |
| Agent as Tool | `agent.as_tool()` | Agent orchestration |

---

## Troubleshooting

**Thread not working?**
- Ensure you pass the same `thread` object to all `run()` calls

**Structured output returns None?**
- Check Pydantic model matches expected data
- Verify `response.value` is not None before accessing

**Agent tool not invoked?**
- Confirm agent is created with correct instructions
- Check tool description is clear

---


## Next Steps

- Build multi-agent systems with orchestration
- Combine patterns for production workflows
- Explore streaming with advanced patterns
