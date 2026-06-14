import random

laters = "1234567890qwertyuiopasdfghjkl!@#$&*"

password = ""
length = 8

for i in range(length):
    password += random.choice(laters)

print(password)
