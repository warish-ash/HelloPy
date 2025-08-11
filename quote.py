name = input("Enter your name: ")

print("\n\nLooks like there's one new email for you.")

import random
q = open("quote.txt" , "r")
quotes = q.readlines()
randomQuote = random.choice(quotes)

print("\n*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*")

print("To: "+ name)
print("\n"+ randomQuote)

index = quotes.index(randomQuote)

a = open("author.txt", "r")
authors = a.readlines()
author = authors[index]
print("\n\nFrom:"+ author)

print("\n*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*^*")