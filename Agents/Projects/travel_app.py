"""
Travel Itinerary Planner - Streamlit App
Interactive web application for planning travel itineraries with real-time flight, hotel, and attraction data.
"""

import streamlit as st
import asyncio
import os
from dotenv import load_dotenv
from serpapi import GoogleSearch
from typing import Optional

from agent_framework.azure import AzureAIAgentClient
from azure.identity.aio import AzureCliCredential
from pydantic import Field
from typing import Annotated

# Load environment variables
load_dotenv()

# SerpAPI Key
SERPAPI_KEY = "bfd3bd7098f2930eb1f1b23f28cfb73918ec05fdb731506347727f7245074a2f"


# Tool functions (same as in the main agent)
def search_flights(
    origin: Annotated[str, Field(description="Origin airport code (e.g., 'JFK', 'LAX')")],
    destination: Annotated[str, Field(description="Destination airport code (e.g., 'CDG', 'LHR')")],
    departure_date: Annotated[str, Field(description="Departure date in YYYY-MM-DD format")],
    return_date: Annotated[Optional[str], Field(description="Return date in YYYY-MM-DD format (optional for one-way)")] = None,
) -> str:
    """Search for flights between origin and destination on specific dates."""
    try:
        flight_type = "1" if not return_date else "2"
        
        params = {
            "engine": "google_flights",
            "departure_id": origin.upper(),
            "arrival_id": destination.upper(),
            "currency": "USD",
            "type": flight_type,
            "outbound_date": departure_date,
            "api_key": SERPAPI_KEY
        }
        
        if return_date:
            params["return_date"] = return_date
        
        search = GoogleSearch(params)
        results = search.get_dict()
        
        if "best_flights" in results and results["best_flights"]:
            best_flights = results["best_flights"][:3]
            flight_info = []
            
            for idx, flight in enumerate(best_flights, 1):
                flights_data = flight.get("flights", [])
                price = flight.get("price", "N/A")
                
                flight_details = f"\n**Option {idx}** - ${price}"
                for leg in flights_data:
                    airline = leg.get("airline", "Unknown")
                    flight_number = leg.get("flight_number", "")
                    departure_time = leg.get("departure_airport", {}).get("time", "")
                    arrival_time = leg.get("arrival_airport", {}).get("time", "")
                    duration = leg.get("duration", "")
                    
                    flight_details += f"\n  {airline} {flight_number} | Depart: {departure_time} | Arrive: {arrival_time} | Duration: {duration}min"
                
                flight_info.append(flight_details)
            
            return f"✈️ **Flight Options from {origin} to {destination}**" + "".join(flight_info)
        else:
            return f"No flights found from {origin} to {destination} on {departure_date}."
            
    except Exception as e:
        return f"Error searching flights: {str(e)}"


def search_hotels(
    location: Annotated[str, Field(description="City or destination name")],
    check_in: Annotated[str, Field(description="Check-in date in YYYY-MM-DD format")],
    check_out: Annotated[str, Field(description="Check-out date in YYYY-MM-DD format")],
) -> str:
    """Search for hotels in a specific location for given dates."""
    try:
        params = {
            "engine": "google_hotels",
            "q": f"{location} Hotels",
            "check_in_date": check_in,
            "check_out_date": check_out,
            "currency": "USD",
            "api_key": SERPAPI_KEY
        }
        
        search = GoogleSearch(params)
        results = search.get_dict()
        
        if "properties" in results and results["properties"]:
            properties = results["properties"][:5]
            hotel_info = []
            
            for idx, hotel in enumerate(properties, 1):
                name = hotel.get("name", "Unknown Hotel")
                rating = hotel.get("overall_rating", "N/A")
                reviews = hotel.get("reviews", 0)
                price = hotel.get("rate_per_night", {}).get("lowest", "N/A")
                
                hotel_info.append(
                    f"\n**{idx}. {name}**\n"
                    f"   ⭐ Rating: {rating}/5 ({reviews} reviews)\n"
                    f"   💰 From ${price}/night"
                )
            
            return f"🏨 **Hotel Options in {location}**" + "".join(hotel_info)
        else:
            return f"No hotels found in {location} for the specified dates."
            
    except Exception as e:
        return f"Error searching hotels: {str(e)}"


def search_attractions(
    location: Annotated[str, Field(description="City or destination name to find attractions")],
) -> str:
    """Search for top attractions and things to do in a location."""
    try:
        params = {
            "engine": "tripadvisor",
            "q": location,
            "ssrc": "a",
            "api_key": SERPAPI_KEY
        }
        
        search = GoogleSearch(params)
        results = search.get_dict()
        
        if "places" in results and results["places"]:
            places = results["places"][:8]
            attraction_info = []
            
            for idx, place in enumerate(places, 1):
                name = place.get("name", "Unknown")
                rating = place.get("rating", "N/A")
                reviews = place.get("reviews", 0)
                category = place.get("category", "Attraction")
                
                attraction_info.append(
                    f"\n{idx}. **{name}** ({category})\n"
                    f"   ⭐ {rating}/5 ({reviews} reviews)"
                )
            
            return f"🎯 **Top Attractions in {location}**" + "".join(attraction_info)
        else:
            return f"No attractions found for {location}."
            
    except Exception as e:
        return f"Error searching attractions: {str(e)}"


# Streamlit app configuration
st.set_page_config(
    page_title="Travel Itinerary Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "agent" not in st.session_state:
    st.session_state.agent = None
if "credential" not in st.session_state:
    st.session_state.credential = None


async def initialize_agent():
    """Initialize the Travel Itinerary Planner agent."""
    if st.session_state.agent is None:
        project_endpoint = os.getenv("AZURE_AI_PROJECT_ENDPOINT") or "https://demofoundry09821.services.ai.azure.com/api/projects/proj-default"
        model_deployment_name = (
            os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
            or os.getenv("AZURE_AI_MODEL_DEPLOYMENT_NAME")
            or "gpt-4.1"
        )

        credential = AzureCliCredential()
        st.session_state.credential = credential
        
        client = AzureAIAgentClient(
            project_endpoint=project_endpoint,
            model_deployment_name=model_deployment_name,
            credential=credential,
            should_cleanup_agent=False,
        )

        agent = client.create_agent(
            name="TravelItineraryPlanner",
            instructions="""You are an expert Travel Itinerary Planner assistant. Your role is to help users plan comprehensive travel itineraries.

When planning a trip, follow this sequential approach:
1. **Understand Requirements**: Ask about destination, dates, budget, and preferences
2. **Search Flights**: Find the best flight options using search_flights()
3. **Find Accommodations**: Search for suitable hotels using search_hotels()
4. **Discover Attractions**: Research local attractions and activities using search_attractions()
5. **Create Itinerary**: Compile everything into a detailed, day-by-day travel plan

Provide:
- Multiple flight options with prices and timings
- Hotel recommendations with ratings and prices
- Top attractions and local experiences
- Practical travel tips and logistics

Always present information clearly with prices, ratings, and relevant details.""",
            tools=[search_flights, search_hotels, search_attractions],
        )
        
        st.session_state.agent = agent


async def get_agent_response(user_message: str):
    """Get response from the agent."""
    if st.session_state.agent is None:
        await initialize_agent()
    
    response = await st.session_state.agent.run(user_message)
    return response.text


# Main UI
st.title("✈️ Travel Itinerary Planner")
st.markdown("### Plan your perfect trip with AI-powered real-time travel data")

# Sidebar
with st.sidebar:
    st.header("🌍 About")
    st.markdown("""
    This AI-powered travel planner helps you:
    - 🛫 Find the best flights
    - 🏨 Discover top-rated hotels
    - 🎯 Explore must-see attractions
    - 📋 Create detailed itineraries
    
    **Powered by:**
    - Azure AI Agent Framework
    - Real-time travel APIs
    - GPT-4 Intelligence
    """)
    
    st.divider()
    
    st.header("💡 Example Queries")
    st.markdown("""
    - "Plan a 5-day trip to Tokyo from NYC in April"
    - "Find hotels in Paris for March 15-20"
    - "What are the top attractions in Rome?"
    - "Search flights from LAX to London on May 1st"
    """)
    
    st.divider()
    
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

# Chat interface
st.markdown("---")

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me to plan your trip..."):
    # Add user message to chat
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get agent response
    with st.chat_message("assistant"):
        with st.spinner("Planning your itinerary..."):
            try:
                response = asyncio.run(get_agent_response(prompt))
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                error_msg = f"⚠️ Error: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray; padding: 20px;'>
        <p>Travel Itinerary Planner | Powered by Azure AI Agent Framework</p>
    </div>
    """,
    unsafe_allow_html=True
)
