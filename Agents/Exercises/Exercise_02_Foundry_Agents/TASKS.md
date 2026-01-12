# Exercise 02: Azure AI Foundry Agents - Tasks

## Overview
Complete the Python scripts to create and register persistent agents on Azure AI Foundry.

**Estimated Time:** 40 minutes

---

## Task 1: Complete foundry_agent_basic.py

### Step 1: Add imports

Under `# Add imports`, add:

```python
import asyncio
import os
from dotenv import load_dotenv
from agent_framework.azure import AzureAIAgentClient
from azure.identity.aio import AzureCliCredential
```

### Step 2: Load environment

Under `# TODO: Call load_dotenv()`, add:

```python
load_dotenv()
```

### Step 3: Create credential

Under `# TODO: Create AzureCliCredential()`, add:

```python
credential = AzureCliCredential()
```

### Step 4: Create Foundry client

Under `# TODO: Create AzureAIAgentClient...`, add:

```python
client = AzureAIAgentClient(
    project_endpoint=project_endpoint,
    model_deployment_name=model_deployment_name,
    credential=credential,
    should_cleanup_agent=False,
)
```

### Step 5: Create and register agent

Under `# TODO: Create agent with name and instructions...`, add:

```python
agent = client.create_agent(
    name="BasicFoundryAgent",
    instructions="You are a helpful and knowledgeable assistant. Provide clear, accurate, and concise answers to questions.",
)
```

### Step 6: Run

```bash
python foundry_agent_basic.py
```

---

## Task 2: Complete foundry_agent_advanced.py

### Step 1: Add imports

Under `# Add imports`, add:

```python
import asyncio
import os
from typing import Annotated
from dotenv import load_dotenv
from agent_framework.azure import AzureAIAgentClient
from agent_framework import HostedCodeInterpreterTool
from azure.identity.aio import AzureCliCredential
from pydantic import Field
```

### Step 2: Define weather function tool

After `# TODO: Define get_weather function...`, add:

```python
@ai_function(description="Get the weather for a given location.")
def get_weather(
    location: Annotated[str, Field(description="The location to get the weather for.")],
) -> str:
    weather_data = {
        "New York": "Sunny with a high of 25°C (77°F), low of 18°C (64°F), 10% chance of rain",
        "Seattle": "Cloudy with a high of 18°C (64°F), low of 12°C (54°F), 30% chance of rain",
        "Los Angeles": "Sunny with a high of 28°C (82°F), low of 20°C (68°F), 5% chance of rain",
    }
    return f"Weather in {location}: {weather_data.get(location, 'Data not available')}"
```

### Step 3: Define temperature conversion tool

After `# TODO: Define convert_temperature function`, add:

```python
@ai_function(description="Convert temperature from Celsius.")
def convert_temperature(
    celsius: Annotated[float, Field(description="Temperature in Celsius")],
    to_unit: Annotated[str, Field(description="Target unit: 'F' or 'K'")] = "F",
) -> str:
    if to_unit.upper() == "F":
        fahrenheit = (celsius * 9/5) + 32
        return f"{celsius}°C = {fahrenheit:.2f}°F"
    elif to_unit.upper() == "K":
        kelvin = celsius + 273.15
        return f"{celsius}°C = {kelvin:.2f}K"
    return f"Unknown unit: {to_unit}"
```

### Step 4: Define compound interest tool

After `# TODO: Define calculate_compound_interest function`, add:

```python
@ai_function(description="Calculate compound interest.")
def calculate_compound_interest(
    principal: Annotated[float, Field(description="Initial amount")],
    annual_rate: Annotated[float, Field(description="Annual rate as percentage")],
    years: Annotated[int, Field(description="Number of years")],
    compounds_per_year: Annotated[int, Field(description="Compounding frequency")] = 12,
) -> str:
    rate = annual_rate / 100
    amount = principal * (1 + rate / compounds_per_year) ** (compounds_per_year * years)
    interest = amount - principal
    return f"${principal:,.2f} at {annual_rate}% for {years} years = ${amount:,.2f} (Interest: ${interest:,.2f})"
```

### Step 5: Create advanced agent with tools

Under `# TODO: Create agent with tools list...`, add:

```python
agent = client.create_agent(
    name="AdvancedFoundryAgent",
    instructions="You are a helpful assistant with access to weather, temperature conversion, and financial calculation tools.",
    tools=[
        get_weather,
        convert_temperature,
        calculate_compound_interest,
        HostedCodeInterpreterTool(),
    ]
)
```

### Step 6: Run

```bash
python foundry_agent_advanced.py
```

---

## Expected Output

### foundry_agent_basic.py
```
✅ Creating Azure AI Agent Client...
✅ Agent registered successfully!
📋 Agent Details:
   - Name: BasicFoundryAgent
   - ID: agent_xxxxxxxxxxxx
   - Status: Active (persisted in Foundry)
```

### foundry_agent_advanced.py
```
✅ Agent registered. ID: agent_yyyyyyyyyyyyyy
✅ Tools available: Weather Function + Code Interpreter
📝 Response: [Agent uses tools to answer queries]
```

---

## Key Learning Points

✓ Creating Azure AI Agent Client for Foundry
✓ Registering persistent agents
✓ Creating custom function tools with @ai_function
✓ Using HostedCodeInterpreterTool
✓ Agent persistence in Azure AI Foundry
