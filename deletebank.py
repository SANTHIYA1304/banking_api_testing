import requests

url = "http://127.0.0.1:5001/api/beneficiaries/1"

headers = {
    "Authorization": "Bearer demo-token-123"
}

response = requests.delete(url, headers=headers)

print("Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 200:

    result = response.json()

    print("Message:", result["message"])

    assert result["message"] == "Beneficiary deleted"

    print("DELETE API TEST PASSED")

else:
    print("DELETE API TEST FAILED")