---
lab:
    title: 'Exercise 5: Sequential Orchestration Pattern'
    description: 'Learn to configure multiple agents to collaborate using sequential orchestration'
---

# Exercise 5: Sequential Orchestration Pattern

In this exercise, you'll practice using the sequential orchestration pattern. You'll create a simple pipeline of three agents that work together to process customer feedback and suggest next steps. You'll create the following agents:

- The Summarizer agent will condense raw feedback into a short, neutral sentence.
- The Classifier agent will categorize the feedback as Positive, Negative, or a Feature request.
- Finally, the Recommended Action agent will recommend an appropriate follow-up step.

You'll learn how to break down a problem, route it through the right agents, and produce actionable results. Let's get started!

> **Tip**: The code used in this exercise is based on the Azure Agent Framework for Python. You can develop similar solutions using alternative SDKs for Microsoft .NET and Java.

This exercise should take approximately **30** minutes to complete.

> **Note**: Some of the technologies used in this exercise are in preview or in active development. You may experience some unexpected behavior, warnings, or errors.

## Prerequisites

Before starting this exercise, ensure you have:

1. An Azure AI Project set up with a deployed model (gpt-4o or gpt-4o-mini)
2. Azure CLI installed and authenticated
3. Python 3.10 or later installed
4. The following environment variables configured:
   - `AZURE_AI_PROJECT_ENDPOINT`: Your Azure AI project endpoint
   - `AZURE_OPENAI_DEPLOYMENT_NAME`: Your deployment name (optional, defaults to gpt-4o-mini)

## Setup and Environment Configuration

### Install Required Libraries

Open your terminal or command prompt and run the following command to install the required libraries:

```bash
pip install python-dotenv azure-identity azure-ai-projects --upgrade
```

### Configure Environment Variables

Create a `.env` file in your working directory with the following content:

```
AZURE_AI_PROJECT_ENDPOINT=<your-project-endpoint>
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o-mini
```

Replace `<your-project-endpoint>` with your actual Azure AI project endpoint. You can find this in the Azure AI Foundry portal under your project's **Overview** page.

## Create the Sequential Orchestration Application

Now you're ready to create the agents for your multi-agent solution! Open the **agents.py** file provided and follow the steps below. Each step corresponds to a specific section in the file with comments indicating where to add code.

### Step 1: Add Required Imports

**Location in agents.py**: Line 2 (after the comment `# Add references`)

Add the following code to reference the namespaces in the libraries you'll need:

```python
import asyncio
import os
from dotenv import load_dotenv

from azure.ai.projects.aio import AIProjectClient
from azure.ai.projects.models import AgentRunStatus
from azure.identity import AzureCliCredential
```

### Step 2: Initialize the Azure Client

**Location in agents.py**: After Step 1 imports (before `def get_agents()`)

Add code to load environment variables and create the Azure AI Project client:

```python
load_dotenv()

project_endpoint = os.getenv("AZURE_AI_PROJECT_ENDPOINT")
if not project_endpoint:
    raise ValueError("Set AZURE_AI_PROJECT_ENDPOINT in your environment or .env file.")

credential = AzureCliCredential()
```


### Step 3: Create the Agents

**Location in agents.py**: Inside the `get_agents()` function (lines 5-14)

1. Under the comment `# Create a summarizer agent`, add:

```python
summarizer_agent = client.agents.create_agent(
    name="SummarizerAgent",
    model="gpt-4o-mini",
    instructions=(
        "Summarize the customer's feedback in one short sentence. Keep it neutral and concise. "
        "Example output: App crashes during photo upload. User praises dark mode feature."
    ),
)
```

2. Under the comment `# Create a classifier agent`, add:

```python
classifier_agent = client.agents.create_agent(
    name="ClassifierAgent",
    model="gpt-4o-mini",
    instructions=(
        "Classify the feedback as one of the following: Positive, Negative, or Feature request. "
        "Respond with ONLY the classification (Positive/Negative/Feature request)."
    ),
)
```

3. Under the comment `# Create a recommended action agent`, add:

```python
action_agent = client.agents.create_agent(
    name="ActionAgent",
    model="gpt-4o-mini",
    instructions=(
        "Based on the summary and classification, suggest the next action in one short sentence. "
        "Example output: Escalate as a high-priority bug for the mobile team. "
        "Log as positive feedback to share with design and marketing. "
        "Log as enhancement request for product backlog."
    ),
)
```

4. Under the comment `# Return a list of agents`, add:

```python
return [summarizer_agent, classifier_agent, action_agent]
```

The order of the agents in this list will determine the sequence of execution during orchestration.

### Step 4: Implement Sequential Orchestration Logic

**Location in agents.py**: In the `agent_response_callback()` function and below it

1. In the `agent_response_callback()` function (line 18), update it to display agent responses:

```python
async def agent_response_callback(agent_name: str, response: str) -> None:
    """Print the response from each agent during orchestration"""
    print(f"\n# {agent_name}")
    print(response)
```

2. Add a new `sequential_orchestration()` function after `agent_response_callback()`:

```python
async def sequential_orchestration(client: AIProjectClient, agents: list, task: str):
    """
    Run agents sequentially where each agent's output becomes the input to the next agent.
    
    Pipeline: Input → Summarizer → Classifier → Action → Output
    """
    
    # Start with the initial task
    current_input = task
    results = []
    
    print(f"\n{'='*60}")
    print("SEQUENTIAL ORCHESTRATION PIPELINE")
    print(f"{'='*60}")
    print(f"\n****** Task Input ******\n{task}\n")
    print(f"{'='*60}")
    print("Processing through agent pipeline...")
    print(f"{'='*60}\n")
    
    # Pass through each agent in sequence
    for i, agent in enumerate(agents):
        print(f"\n[Step {i+1}] Running {agent.name}...")
        print("-" * 40)
        
        # Create a thread for the agent
        thread = client.agents.create_thread()
        
        # Add the message to the thread
        client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=current_input,
        )
        
        # Run the agent
        run = client.agents.create_run(
            thread_id=thread.id,
            assistant_id=agent.id,
        )
        
        # Wait for completion
        while run.status not in [AgentRunStatus.COMPLETED, AgentRunStatus.FAILED]:
            await asyncio.sleep(1)
            run = client.agents.get_run(thread_id=thread.id, run_id=run.id)
        
        if run.status == AgentRunStatus.FAILED:
            print(f"ERROR: Agent {agent.name} failed")
            continue
        
        # Get the response
        messages = client.agents.list_messages(thread_id=thread.id)
        response = messages.data[0].content[0].text
        
        # Display agent response
        await agent_response_callback(agent.name, response)
        
        # Store result
        results.append({
            'agent': agent.name,
            'output': response
        })
        
        # Clean up thread
        client.agents.delete_thread(thread.id)
        
        # Pass this agent's output as input to the next agent
        current_input = response
    
    # The final output is from the last agent
    final_result = results[-1]['output'] if results else "No results"
    
    print(f"\n{'='*60}")
    print(f"***** Final Result *****\n{final_result}")
    print(f"{'='*60}\n")
    
    return results
```

### Step 5: Create the Main Function

**Location in agents.py**: Inside the `async def main()` function (lines 22-46)

In the `main()` function, add the following code:

1. Under the comment `# Initialize the input task`, add code to set up the Azure client and get agents:

```python
async with AIProjectClient(endpoint=project_endpoint, credential=credential) as client:
    # Create agents
    agents = get_agents(client)
    
    # Test cases (customer feedback)
    test_tasks = [
        {
            "name": "Test Case 1: Bug Report",
            "feedback": "I tried updating my profile picture several times today, but the app kept freezing halfway through the process. I had to restart it three times, and in the end, the picture still wouldn't upload. It's really frustrating and makes the app feel unreliable."
        },
        {
            "name": "Test Case 2: Feature Request",
            "feedback": "I use the dashboard every day to monitor metrics, and it works well overall. But when I'm working late at night, the bright screen is really harsh on my eyes. If you added a dark mode option, it would make the experience much more comfortable."
        },
        {
            "name": "Test Case 3: Positive Feedback",
            "feedback": "I reached out to your customer support yesterday because I couldn't access my account. The representative responded almost immediately, was polite and professional, and fixed the issue within minutes. Honestly, it was one of the best support experiences I've ever had."
        }
    ]
```

2. Under the comment `# Create a sequential orchestration...`, add code to run the orchestration for each test case:

```python
    # Run orchestration for each test case
    for test_case in test_tasks:
        print(f"\n\n{'#'*60}")
        print(f"# {test_case['name']}")
        print(f"{'#'*60}")
        
        await sequential_orchestration(client, agents, test_case['feedback'])
        
        # Small delay between test cases
        await asyncio.sleep(2)
```

3. Under the comment `# Clean up agents...`, add code to delete the agents:

```python
    # Clean up agents
    print("\n\nCleaning up agents...")
    for agent in agents:
        client.agents.delete_agent(agent.id)
        print(f"✓ Deleted agent: {agent.name}")
```

## Running the Exercise

Now you're ready to run your code and watch your AI agents collaborate!

### Option 1: Run from Command Line

Navigate to the directory containing `sequential_orchestration.py` and run:

```bash
python sequential_orchestration.py
```

### Option 2: Run with Azure CLI Authentication

If you haven't already authenticated with Azure CLI, run:

```bash
az login
```

Then run the script:

```bash
python sequential_orchestration.py
```

The script will:
1. Create all three agents (Summarizer, Classifier, Action)
2. Process 3 customer feedback test cases through the pipeline
3. Display each agent's response
4. Show the final result for each test case
5. Clean up by deleting the agents

### Expected Output

You should see output similar to the following:

```output
============================================================
SEQUENTIAL ORCHESTRATION PIPELINE
============================================================

****** Task Input ******
I tried updating my profile picture several times today, but the app kept freezing...

============================================================
Processing through agent pipeline...
============================================================

[Step 1] Running SummarizerAgent...
----------------------------------------

# SummarizerAgent
App freezes during profile picture upload, preventing completion.

[Step 2] Running ClassifierAgent...
----------------------------------------

# ClassifierAgent
Negative

[Step 3] Running ActionAgent...
----------------------------------------

# ActionAgent
Escalate as a high-priority bug for the development team.

============================================================
***** Final Result *****
Escalate as a high-priority bug for the development team.
============================================================
```

## Key Concepts in Sequential Orchestration

### 1. **Pipeline Execution**
Agents execute in a predefined sequence. Each agent's output becomes the input for the next agent.

### 2. **Specialization**
Each agent has a focused role with specific instructions, making the system maintainable and predictable.

### 3. **Thread Management**
Each agent interaction creates a thread, allowing for isolated conversations and proper cleanup.

### 4. **Input Transformation**
The sequential nature allows for data transformation at each stage of the pipeline.

## Summary

In this exercise, you practiced sequential orchestration, combining multiple specialized agents into a single, streamlined workflow. You learned how to:

- Create specialized agents with focused instructions
- Implement sequential orchestration where each agent's output feeds into the next
- Manage agent threads and resources properly
- Process data through a multi-stage pipeline
- Clean up resources after execution

Great work! You've mastered one of the fundamental patterns in multi-agent systems.
