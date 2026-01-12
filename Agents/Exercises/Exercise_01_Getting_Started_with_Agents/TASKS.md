# Exercise 01: Getting Started with Microsoft Agent Framework - Tasks

## Overview
Complete the provided Python scripts by adding the missing code snippets from this guide.

**Estimated Time:** 30 minutes

---

## Task 1: Complete basic_agent.py

### Step 1: Add imports

In `basic_agent.py`, under the comment `# Add imports`, add:

```python
import asyncio
import os
from dotenv import load_dotenv
from agent_framework.azure import AzureOpenAIChatClient
from azure.identity import DefaultAzureCredential
```

### Step 2: Load environment variables

Under the comment `# TODO: Call load_dotenv()`, add:

```python
load_dotenv()
```

### Step 3: Get environment variables

Under the comment `# TODO: Get AZURE_OPENAI_ENDPOINT...`, add:

```python
endpoint = os.getenv('AZURE_OPENAI_ENDPOINT')
deployment_name = os.getenv('AZURE_OPENAI_DEPLOYMENT_NAME')
api_key = os.getenv('AZURE_OPENAI_API_KEY')
```

### Step 4: Create the chat client

Under the comment `# TODO: Create AzureOpenAIChatClient...`, add:

```python
chat_client = AzureOpenAIChatClient(
    endpoint=endpoint,
    deployment_name=deployment_name,
    api_key=api_key,
)
```

### Step 5: Create the agent

Under the comment `# TODO: Create an agent...`, add:

```python
agent = chat_client.create_agent(
    instructions="You are good at telling jokes. Keep jokes clean and funny.",
    name="Joker"
)
```

### Step 6: Run the agent

Under the comment `# TODO: Run the agent...`, add:

```python
result1 = await agent.run(query1)
```

### Step 7: Run the script

```bash
python basic_agent.py
```

---

## Task 2: Complete streaming_agent.py

### Step 1: Add imports

Same as Task 1, Step 1.

### Step 2: Add streaming code

Under the comment `# TODO: Use async for loop...`, add:

```python
async for update in agent.run_stream(query):
    if update.text:
        print(update.text, end="", flush=True)
```

### Step 3: Run the script

```bash
python streaming_agent.py
```

---

## Expected Output

### basic_agent.py
```
Using endpoint: https://your-endpoint.openai.azure.com/
Using deployment: your-model-name
✓ Chat client created successfully

Creating agent with custom instructions...
✓ Agent 'Joker' created successfully

Query 1: Tell me a joke about a pirate.

Agent Response:
------------------------------------------------------------
[Pirate joke appears here]
------------------------------------------------------------
```

### streaming_agent.py
```
Streaming response: [Text appears word by word in real-time]
```

---

## Key Learning Points

✓ Creating an Azure OpenAI chat client
✓ Defining agents with instructions
✓ Running queries synchronously
✓ Streaming responses asynchronously
✓ Difference between `run()` and `run_stream()`
