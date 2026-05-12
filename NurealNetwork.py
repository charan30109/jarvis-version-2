import numpy as np
import nltk
from nltk.stem.porter import PorterStemmer

Stammer = PorterStemmer()

def tokenize(sentence):
    sentence = str(sentence)
    return nltk.word_tokenize(sentence)

def steam(word):
    return Stammer.stem(word.lower())

def bag_of_word(tokenized_sentence,words):
    sentence_word = [steam(word) for word in tokenized_sentence]
    bag = np.zeros(len(words),dtype = np.float32)

    for idx , w in enumerate(words):
        if w in sentence_word:
            bag[idx] = 1
        
    return bag