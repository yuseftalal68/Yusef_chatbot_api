import requests
from urllib.parse import quote

print("hello my name is yusef, merry christmas!!!")

print("ask ai anything. \n")

while True:
    question = input("you ")
    
    if question.lower() == "quit":
        break

        response = response.get("https://text.pollinations.ai/" + qoute (question))
        print("ai", response.text)
        print()

