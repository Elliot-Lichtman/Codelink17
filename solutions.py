# THE COMPUTER ALWAYS WINS
# MIT PRESS
#
# CodeLink 17
# Imitation
# last revised 12/25/24

# There are countless ways to build an imitation engine using the ideas from
# Chapter Ten. I suggest starting with something simple that is easy to debug,
# and then later adding more complicated details.  For instance, maybe start
# by searching the sample text to identify every unique 4-character phrase.
# Then, for each phrase, take note of what characters come next, and how often.
# Using that information, you can generate text that follows similar patterns.


import random

def makeChain (sample, chainLength):

    # use this function to build a chain based on some sample text

    # make the first n-character phrase
    phrase = ""
    for i in range(chainLength):
        phrase += sample[i]
    # define some helpful variables
    chain = []                 # the chain
    chainLink = []             # each link is a n-char phrase, plus a list of the letters that come next
    chainLink.append(phrase)   # add this first phrase to the first link
    chain.append(chainLink)    # then add this link to the chain
    
        
    # now, go through the remaining letters in the sample, building the chain 
    for letter in range(chainLength, len(sample)):

        # find the current n-character phrase in the chain
        key = 0
        while phrase != chain[key][0]:
            key = key + 1

        # what letter comes next? add it to the relevant link
        chain[key].append(sample[letter])
            
        # create the next phrase
        newphrase = ""
        for i in range(1, chainLength):
            newphrase += phrase[i]

        phrase = newphrase
        phrase = phrase + sample[letter]

        # add the phrase to the chain if it is new
        found = False
        for counter in range(len(chain)):
            if chain[counter][0] == phrase:
                found = True

        if not found:
            # add it to the chain
            nextLtr = []
            nextLtr.append(phrase)
            chain.append(nextLtr)

    return chain
        


def talk (chain, phrase, chainLength):

    lettersUsed = 0

    # start with a phrase that is in the sample
    print(phrase, end="")

    while lettersUsed < 1000:

        # find the phrase in the chain
        counter = 0
        while chain[counter][0] != phrase:
            counter = counter + 1

        # randomly choose a permissible next letter
        numExamples = len(chain[counter])-1
        choice = random.randint(1, numExamples)
        print(chain[counter][choice], end="")
        lettersUsed = lettersUsed + 1

        # create the next phrase
        newphrase = ""
        for i in range(1, chainLength):
            newphrase += phrase[i]

        phrase = newphrase
        phrase = phrase + chain[counter][choice]


# main program
# ############

# NOTE:
# Use simple sample text for now, so that you can easily debug.
# Later, you can add more complicated, longer samples like Taylor Swift lyrics or Shakespeare.
sample = "This dog. This cat. This dog. This horse. This dog. This mouse. This dog. This rat. This dog."

# If you want to add longer text, paste into a file named "sample.txt" in the same folder
# as this Python code, and it will read the file!
"""
with open('TaylorSwift.txt', 'r') as file:
    sample = file.read()"""

# define variables
trainedChain = []

# Define how many characters back you want the chain to look
# Question: What does the output look like with chainLength = 4?
# How about chainLength = 10? Why not do chainLength 100?
chainLength = int(input("How long do you want the chain? "))
trainedChain = makeChain(sample, chainLength)

print("Made chain!")
print()
talk(trainedChain, sample[:chainLength], chainLength)
print(" ... Enough.")
print()
print()