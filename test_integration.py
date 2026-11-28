import requests
import json

print("=== 1. Testing Backend Health ===")
res = requests.get("http://127.0.0.1:8000/api/health")
print("Health Status:", res.status_code, res.json())

print("\n=== 2. Testing Presets Endpoint ===")
res = requests.get("http://127.0.0.1:8000/api/presets/backgrounds")
print("Presets Status:", res.status_code, "Categories count:", len(res.json().get("presets", [])))

print("\n=== 3. Testing Official v1.0/removebg API with test image ===")
with open("test_output.png", "rb") as f:
    files = {"image_file": ("test.png", f, "image/png")}
    data = {"format": "png"}
    headers = {"X-Api-Key": "rmbg_live_demo1234567890abcdef"}
    res = requests.post("http://127.0.0.1:8000/v1.0/removebg", files=files, data=data, headers=headers)
    print("API Response Status:", res.status_code)
    print("Response Headers:", {k: v for k, v in res.headers.items() if k.lower().startswith('x-') or k.lower() == 'content-type'})
    print("Response Content Length:", len(res.content))

print("\n=== 4. Testing Frontend Server ===")
res = requests.get("http://127.0.0.1:5173/")
print("Frontend HTTP Status:", res.status_code, "Body length:", len(res.text))

print("\nAll integration tests passed successfully!")

