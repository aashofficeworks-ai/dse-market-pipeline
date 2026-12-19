import requests

url = "https://jsonplaceholder.typicode.com/posts/99999"
response = requests.get(url, timeout =10)

print(response.status_code)
print(response.json()["title"])