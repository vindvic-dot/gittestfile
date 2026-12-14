import os
import requests

token = os.environ["GITHUB_TOKEN"]
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json",
}

response = requests.get("https://api.github.com/user/repos", headers=headers)
response.raise_for_status()

for repo in response.json():
    print(repo["full_name"])
