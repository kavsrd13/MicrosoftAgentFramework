from serpapi import GoogleSearch

params = {
  "engine": "tripadvisor",
  "q": "Rome",
  "ssrc": "a",
  "api_key": "bfd3bd7098f2930eb1f1b23f28cfb73918ec05fdb731506347727f7245074a2f"
}

search = GoogleSearch(params)
results = search.get_dict()
places = results["places"]