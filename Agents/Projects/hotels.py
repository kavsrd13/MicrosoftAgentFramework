from serpapi import GoogleSearch

params = {
  "engine": "google_hotels",
  "q": "Bali Resorts",
  "check_in_date": "2026-03-07",
  "check_out_date": "2026-03-12",
  "api_key": "bfd3bd7098f2930eb1f1b23f28cfb73918ec05fdb731506347727f7245074a2f"
}

search = GoogleSearch(params)
results = search.get_dict()
properties = results["properties"]