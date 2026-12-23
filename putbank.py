import requests

url = "http://127.0.0.1:5001/api/beneficiaries/1"

headers = {
    "Authorization": "Bearer demo-token-123",
    "Content-Type": "application/json"
}

data = {
    "name": "Priya Sharma",
    "account_number": "9876543210"
}

response = requests.put(url, json=data, headers=headers)

print("Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 200:

    result = response.json()

    assert result["data"]["name"] == "Priya Sharma"

    print("PUT API TEST PASSED")

else:
    print("PUT API TEST FAILED")