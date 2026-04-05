import re, random
from colorama import Fore, init

init(autoreset=True)

destinations = {
    "Beaches": ["Maldives", "Bali", "Phuket"], 
    "Mountains" : ["Swiss Alps", "Rocky Mountains", "Himalayas"], 
    "Cities" : ["Paris", "New York", "Tokyo"]
}

jokes = [
    "Why don't programmers like nature? It has too many bugs!", 
    "Why did the computer go to the doctor? Because it had a virus!", 
    "Why do travellers always feel warm? Because of all their hot spots!"
]

def normalize_input(text):
    return re.sub(r"\s+", "", text.strip().lower())

def recommend():
    print(Fore.CYAN + "Travel Bot: Beaches, Mountains, or Cities?")
    preference = (Fore.YELLOW + input("You: "))
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN + f"Travel Bot: How about {suggestion}?")
        print(Fore.CYAN + "Travel Bot: Do you like it (yes/no)?")
        answer = input(Fore.YELLOW + "You: ").lower()

        if answer == "yes":
            print(Fore.GREEN + f"Travel Bot: Awesome! Enjoy{suggestion}!")
        elif answer == "no":
            print(Fore.RED + "Travel Bot: Let's try another.")
            recommend()
        else: 
            print(Fore.RED + "Travel Bot: Sorry! I don't have that type of destination.")
            recommend()

def packing_tips():
    print(Fore.CYAN + "Travel Bot: Where to?")
    location = normalize_input(input(Fore.YELLOW + "You: "))
    print(Fore.CYAN + "Travel Bot: How many days?")
    days  = input(Fore.YELLOW + "You: ")

    print(Fore.GREEN + f"Travel Bot: Packing tips for {days} days in {location}:")
    print(Fore.GREEN + "- Pack versatile clothes")
    print(Fore.GREEN + "- Bring chargers/adapters")
    print(Fore.GREEN + "- Check the weather forecast")