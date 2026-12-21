import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")
print("Loaded API_KEY:", API_KEY)

headers = {"X-API-Key": API_KEY}

print("\n----- HEADERS -----")
try:
    res = requests.get("https://httpbin.org/headers", headers=headers, timeout=5)
    res.raise_for_status()
    received_key = res.json().get("headers", {}).get("X-Api-Key")
    print(f"Server received key: {received_key}")
except requests.exceptions.Timeout:
    print("Timeout after 5 seconds: please try again")
except requests.exceptions.ConnectionError:
    print("Connection Error: check your internet")
except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")

print("\n----- TIMEOUT TEST -----")
try:
    res = requests.get("https://httpbin.org/delay/10", timeout=3)
    print(res.status_code)
except requests.exceptions.Timeout:
    print("Timeout after 3 seconds: please try again")
except requests.exceptions.ConnectionError:
    print("Connection Error: check your internet")

print("\n----- 500 ERROR TEST -----")
try:
    res = requests.get("https://httpbin.org/status/500", timeout=5)
    res.raise_for_status()
except requests.exceptions.HTTPError:
    print("Server error 500 handled")
except requests.exceptions.Timeout:
    print("Timeout after 5 seconds: please try again")

print("\n----- NESTED JSON -----")
try:
    res = requests.get("https://httpbin.org/json", timeout=5)
    data = res.json()
    title = data.get("slideshow", {}).get("title")
    author = data.get("slideshow", {}).get("author")
    first_slide = data.get("slideshow", {}).get("slides", [{}])[0].get("title")
    result = {"title": title, "author": author, "first_slide": first_slide, "api_key_used": API_KEY}
    print(result)
    with open("result.json", "w") as f:
        json.dump(result, f, indent=2)
    print("Saved to result.json")
except requests.exceptions.Timeout:
    print("Timeout after 5 seconds: please try again")
except requests.exceptions.ConnectionError:
    print("Connection Error: check your internet")