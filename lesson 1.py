
# interactive conversation between computer and human
def ask(prompt):
    try:
        return input(prompt)
    except EOFError:
        return ''


print("Hello! I'm the computer. Let's chat.")
name = ask("What's your name? ")
if name:
    print(f"Nice to meet you, {name}!")
else:
    print("Nice to meet you, stranger!")

age = ask("How old are you? ")
if age.isdigit():
    print(f"Cool — {age} years young.")
elif age:
    print(f"Thanks for sharing: {age}.")

color = ask("What's your favorite color? ")
if color:
    print(f"{color.capitalize()} is a lovely color.")

hobby = ask("What do you like to do for fun? ")
if hobby:
    print(f"That sounds fun — I would like to learn about {hobby}.")

ready = ask("Shall we say goodbye? (yes/no) ").strip().lower()
if ready in ('y', 'yes'):
    print("Goodbye! It was nice talking to you.")
else:
    print("Alright, we can keep chatting another time.")
