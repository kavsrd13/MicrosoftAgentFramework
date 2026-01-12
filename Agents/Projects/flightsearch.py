from serpapi import GoogleSearch

params = {
  "engine": "google_flights",
  "departure_id": "CDG",
  "arrival_id": "AUS",
  "currency": "USD",
  "type": "2",
  "outbound_date": "2026-03-03",
  "api_key": "bfd3bd7098f2930eb1f1b23f28cfb73918ec05fdb731506347727f7245074a2f"
}

search = GoogleSearch(params)
results = search.get_dict()
best_flights = results["best_flights"]