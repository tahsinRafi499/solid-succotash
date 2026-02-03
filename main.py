import random

low = 1
high = 100
options = ("rock", "paper", "scissors")
cards = [ "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

#number = random.randint(1, 6)
#number = random.randint(low, high)
#number = random.random()
# this function is for randomm floating point
#option = random.choice(options)
random.shuffle(cards)


print(cards)
#print which variable u want to print like options, number, cards