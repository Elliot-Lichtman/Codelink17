# THE COMPUTER ALWAYS WINS
# MIT PRESS
#
# CodeLink 17
# Imitation
# last revised 4/28/26

# There are countless ways to build an imitation engine using the ideas from
# Chapter Ten. I suggest starting with something simple that is easy to debug,
# and then later adding more complicated details.  For instance, maybe start
# by searching the sample text to identify every unique 4-character phrase.
# Then, for each phrase, take note of what characters come next, and how often.
# Using that information, you can generate text that follows similar patterns.


import random

def makeChain (sample, chainLength):

    # use this function to build a chain based on some sample text

    # How should chain be organized? Each link needs to have:
    # 1) The starting phrase
    # 2) Every possible character that came after it
    chain = []

    print("This needs to be implemented!")

    return chain
        


def talk (chain, phrase, chain_length):

    lettersUsed = 0

    # start with a phrase that is in the sample
    print(phrase, end="")

    while lettersUsed < 1000:

        # find the phrase in the chain, then choose from the options!
        print("Needs to be implemented")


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