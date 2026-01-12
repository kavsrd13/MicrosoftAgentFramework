# Travel Itinerary Planner Agent

An AI-powered travel planning system that designs detailed travel itineraries using real-time flight, hotel, and attraction data.

## Features

- **Real-time Flight Search**: Finds the best flight options with prices and schedules
- **Hotel Discovery**: Searches top-rated hotels with pricing and reviews
- **Attraction Recommendations**: Discovers must-see places and activities via TripAdvisor
- **Sequential Orchestration**: Systematically builds comprehensive travel plans
- **Azure AI Foundry Integration**: Registered and managed in Azure cloud
- **Streamlit Web Interface**: Interactive chat-based planning experience

## Architecture

### Orchestration Pattern: Sequential Agent Workflow

The agent follows a structured sequential approach:
1. Understand user requirements (destination, dates, preferences)
2. Search and present flight options
3. Find suitable accommodations
4. Discover local attractions and activities
5. Compile comprehensive day-by-day itinerary

### Tool Functions

- `search_flights()`: Google Flights API via SerpAPI
- `search_hotels()`: Google Hotels API via SerpAPI  
- `search_attractions()`: TripAdvisor API via SerpAPI

## Setup

### Prerequisites

```bash
pip install streamlit python-dotenv google-search-results agent-framework-azure-ai azure-identity
```

### Environment Variables

Create a `.env` file:
```
AZURE_AI_PROJECT_ENDPOINT=<your-azure-ai-foundry-endpoint>
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4.1
```

## Usage

### Run the Agent Standalone

```bash
python travel_itinerary_agent.py
```

This will:
- Register the agent in Azure AI Foundry
- Execute a sample travel planning query
- Display flight, hotel, and attraction results

### Run the Streamlit App

```bash
streamlit run travel_app.py
```

Then open your browser and interact with the AI travel planner through the chat interface.

## Example Queries

- "Plan a 5-day trip to Paris from New York departing March 15, 2026"
- "Find me hotels in Bali for a week in April"
- "What are the top attractions in Tokyo?"
- "Search round-trip flights from LAX to London in May"

## Agent Details

- **Name**: TravelItineraryPlanner
- **Model**: GPT-4.1
- **Tools**: 3 (Flights, Hotels, Attractions)
- **Deployment**: Azure AI Foundry (persistent)
- **Authentication**: Azure CLI credentials

## API Keys

The project uses SerpAPI for real-time travel data. The API key is included in the code for demonstration purposes.

## License

Educational/Demo Project
