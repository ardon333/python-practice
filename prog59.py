"""
Python Requests Library is a simple and powerful tool to send HTTP requests and interact with web resources. 
It allows you to easily send GET, POST, PUT, DELETE, PATCH, HEAD 
requests to web servers, handle responses, and work with REST APIs and web scraping tasks.


"""


import requests
import json
# response=requests.get("https://www.google.com")

# # print(response.text)
# print(response.status_code)
# print(response.url)


url=f"https://newsapi.org/v2/everything?q=epstein&pagesize=1&apiKey=c0ffccaff070465f8f66596d34eb0132"

response=requests.get(url)

# print(response.text)

info=json.loads(response.text)
pretty=json.dumps(info,indent=6)

# print(info)
print(type(info))
print(info.keys())
print(info["articles"])
