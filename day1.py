import requests

try:
    r = requests.get("https://api.github.com/users/abcxyz999888777", timeout=10)
    print("Status:", r.status_code)

    if r.status_code == 200:
        data = r.json()   # JSON becomes a dictionary
        print("Name:", data["name"])
        print("Followers:", data["followers"])
except requests.exceptions.RequestException:
    print("Could not connect. Check your internet.")