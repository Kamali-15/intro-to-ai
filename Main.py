print("Hello! I am AI Bot. what's your name? : " )

name = input()

print(f"Nice to meet you, {name}!")

print("how are you feeling today? (good/bad) :")
mood = input().lower()

if mood == "good":
    print("i'm glad to hear that!")
elif mood == "bad":
    print("i'm sorry to hear that. hope things get better soon.")
else:
    print("I see. Sometimes its hard to put feelings into words.")

print(f"it was nice chatting with you {name}.Goodbye!")