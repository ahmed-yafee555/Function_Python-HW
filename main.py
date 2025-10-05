def greetings(name,msg):
    result = f"Hi {msg}. I am {name}."
    return result

f_name = input("Please enter your name")
f_msg = input("Please enter your wishing")

intro = greetings(f_name, f_msg)
print(intro)

