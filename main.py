import requests

url = "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"

def get_fact():
    response = requests.get(url)
    if response.status_code == 200:
        fact = response.json()
        print(f"Did you know {fact['text']}")
    else:
        print("Error - Unsuccessful!")

while True:
    choice = input("Press 'Enter' to get a random fact or 'q' to quit: ")
    if choice == 'q' or choice == 'Q':
        print("Exiting...")
        break
    
    get_fact()