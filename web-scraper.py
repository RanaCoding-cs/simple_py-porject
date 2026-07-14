import requests

url = "https://example.com"
response = requests.get(url)

# ওয়েবসাইটের প্রথম ৫০০টি ক্যারেক্টার প্রিন্ট করে দেখাবে
print(response.text[:500])
