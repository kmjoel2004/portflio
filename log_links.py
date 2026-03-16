import json

try:
    with open('links_json.json', 'r') as f:
        links = json.load(f)
        with open('output_links.txt', 'w') as out:
            for i, l in enumerate(links):
                out.write(f"[{i}] {l['uri']}\n")
    print("Successfully wrote links to output_links.txt")
except Exception as e:
    print(f"Error: {e}")
