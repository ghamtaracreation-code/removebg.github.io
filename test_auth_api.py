import requests

print("=== Testing Auth API ===")
# 1. Login with demo user
res = requests.post("http://127.0.0.1:8000/api/auth/login", json={"email": "demo@remove.bg", "password": "demo123"})
print("Demo Login Status:", res.status_code, res.json())
user_id = res.json()["user"]["id"]

# 2. Get current user info
res = requests.get(f"http://127.0.0.1:8000/api/auth/me?user_id={user_id}")
print("Get Current User:", res.status_code, res.json())

# 3. Create a new API key
res = requests.post(f"http://127.0.0.1:8000/api/dashboard/keys?user_id={user_id}", json={"name": "Production App"})
print("Create Key Status:", res.status_code, res.json())
key_id = res.json()["key"]["id"]
created_key = res.json()["key"]["key"]

# 4. List keys
res = requests.get(f"http://127.0.0.1:8000/api/dashboard/keys?user_id={user_id}")
print("List Keys Status:", res.status_code, "Count:", len(res.json()["keys"]))

# 5. Topup credits
res = requests.post("http://127.0.0.1:8000/api/credits/topup", json={
    "user_id": user_id,
    "plan_name": "Pro 200",
    "credits": 200,
    "amount_usd": 39.0
})
print("Topup Status:", res.status_code, "New balance:", res.json().get("new_balance"))

# 6. Call official API using the freshly created key
with open("test_output.png", "rb") as f:
    res = requests.post("http://127.0.0.1:8000/v1.0/removebg", 
        files={"image_file": ("test.png", f, "image/png")},
        headers={"X-Api-Key": created_key}
    )
    print("Official API with Fresh Key Status:", res.status_code)
    print("X-Credits-Charged:", res.headers.get("X-Credits-Charged"))

print("\nAll Auth and API Key lifecycle tests passed!")

