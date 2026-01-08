import random
import string

letters=string.ascii_letters

l=""
counter=0
while l != "w":
    l=random.choice(letters)
    print(f"la lettres choisie est{l}")
    counter+=1

print(f"Le nombre de tirage effectue est {counter}")