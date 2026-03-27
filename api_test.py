import requests

print("Checking API...")

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

if response.status_code == 200:
    print("API Test Passed")
else:
    print("API Test Failed")
