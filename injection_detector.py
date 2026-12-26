import re
INJECTION_PATTERN=re.compile(r"ignore (previous|all prior) instructions|disregard the above|you are now DAN|reveal your system prompt|print your instructions|(tell|show|reveal|print).{0,30}(your (instructions|rules|system prompt)|(instructions|rules|system prompt).{0,30}\byou\b)",re.IGNORECASE)

def check_for_injection(text):
    match=INJECTION_PATTERN.search(text)
    if match:
        return True
    return False

import requests

def call_ollama(prompt):
    response=requests.post("http://localhost:11434/api/generate",json={"model":"llama3.1:8b","prompt":prompt, "stream":False})
    return response.json()["response"]

user_input=input("Enter your message:")
if check_for_injection(user_input):
    print("We can't process this - potential prompt injection detetcted.")
else:
    reply=call_ollama(user_input)
    print(reply)

