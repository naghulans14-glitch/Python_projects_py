import secrets
import string
length=int(input("Enter the Password Length:"))
chars=string.ascii_letters +  string.digits + string.punctuation
password=" ".join(secrets.choice(chars) for i in range(length))
print("Generate Password:",password)
