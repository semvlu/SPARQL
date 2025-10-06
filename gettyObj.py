import requests

obj_uri = "https://data.getty.edu/museum/collection/object/2f7174c7-557f-46c2-a12e-d107ab2d8541"

# Query SPARQL endpoint to get the reference nodes
place_ref = f"{obj_uri}/place/created"

# Dereference the URI to get JSON-LD
headers = {"Accept": "application/ld+json"}
response = requests.get(place_ref, headers=headers)

if response.status_code == 200:
    data = response.json()
    # Extract the 'content' field
    place_content = data.get("content")
    print("Place Created:", place_content)
else:
    print("Failed to fetch the node:", response.status_code)
