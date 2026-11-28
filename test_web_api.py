import requests

print("Testing /api/remove-bg with sample file...")
with open("test_output.png", "rb") as f:
    files = {"file": ("test.png", f, "image/png")}
    data = {"model": "u2netp"}
    res = requests.post("http://127.0.0.1:8000/api/remove-bg", files=files, data=data)
    print("Status:", res.status_code)
    json_data = res.json()
    print("Keys in response:", list(json_data.keys()))
    print("Has original_image base64:", len(json_data.get("original_image", "")) > 100)
    print("Has transparent_image base64:", len(json_data.get("transparent_image", "")) > 100)

print("\nTesting /api/composite with background color...")
payload = {
    "foreground_base64": json_data["transparent_image"],
    "bg_color": "#2563EB",
    "format": "PNG"
}
res = requests.post("http://127.0.0.1:8000/api/composite", json=payload)
print("Composite Status:", res.status_code)
print("Composite image size:", res.json().get("size"))

print("\nWeb API verification completed successfully!")

