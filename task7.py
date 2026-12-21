import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def explain_status(code):
    messages = {
        200: "Success - Request completed successfully",
        201: "Created - New resource created successfully",
        400: "Bad Request - Invalid request",
        401: "Unauthorized - Authentication required",
        404: "Not Found - Requested resource does not exist",
        500: "Internal Server Error - Server problem"
    }
    return messages.get(code, "Unknown status code")

# 1. GET - first 5 users
print("----- GET USERS -----")
response = requests.get(f"{BASE_URL}/users")
if response.status_code == 200:
    users = response.json()
    for user in users[:5]:
        print(user["id"], user["name"], user["email"])

# 2. POST
print("\n----- POST -----")
post_data = {"title": "My First Post", "body": "Learning REST API using Python", "userId": 1}
response = requests.post(f"{BASE_URL}/posts", json=post_data)
print(f"POST: {response.status_code}, id: {response.json()['id']}")

# 3. PUT
print("\n----- PUT -----")
put_data = {"id": 1, "title": "Updated Title", "body": "Updated post content", "userId": 1}
response = requests.put(f"{BASE_URL}/posts/1", json=put_data)
print("PUT:", response.status_code)

# 4. PATCH
print("\n----- PATCH -----")
response = requests.patch(f"{BASE_URL}/posts/1", json={"title": "Partially Updated Title"})
print("PATCH:", response.status_code)

# 5. DELETE
print("\n----- DELETE -----")
response = requests.delete(f"{BASE_URL}/posts/1")
print("DELETE:", response.status_code)

# 6. GET invalid post
print("\n----- GET INVALID POST -----")
response = requests.get(f"{BASE_URL}/posts/9999")
if response.status_code == 404:
    print("GET /posts/9999 -> 404 Not found")

# 7. Explain codes
print("\n----- STATUS CODE EXPLANATION -----")
for code in [200, 201, 400, 401, 404, 500]:
    print(code, ":", explain_status(code))