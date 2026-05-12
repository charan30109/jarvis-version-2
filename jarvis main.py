import random
import torch
import json
from brain import NeuralNet
from NurealNetwork import bag_of_word,tokenize
from listen import listen
from speak import say
from task import non_input
from task import input
from keyboard import write
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
with open('intents.json','r') as json_data:
    intents = json.load(json_data)

FILE = 'traindata.pth'
data = torch.load(FILE)
input_size = data["input_size"]
hidden_size = data['hidden_size']
output_size = data['output_size']
all_words = data['all_words']
tags = data['tags']
model_state = data['model_state']

model = NeuralNet(input_size,hidden_size,output_size).to(device)
model.load_state_dict(model_state)
model.eval()

# --------------------------------------------------------------
name = "jarvis"

def main():
    sentence = listen()
    r = str(sentence)

    if "bye" in sentence :
        exit()

    sentence = tokenize(sentence)
    X = bag_of_word(sentence,all_words)
    X = X.reshape(1,X.shape[0])
    X = torch.from_numpy(X).to(device)

    output = model(X)

    _ , pridected = torch.max(output,dim= 1)
    tag = tags[pridected.item()]
    probs = torch.softmax(output,dim = 1)
    
    prob = probs[0][pridected.item()]
    
    if prob.item() > 0.75:
        for intent in intents['intents']:
            if tag == intent['tags']:
                replay = random.choice(intent['responses'])

                if "time" in replay:
                    non_input(replay)

                elif "date" in replay:
                    non_input(replay)

                elif "day" in replay:
                    non_input(replay)

                elif "wikipedia" in replay:
                    input(replay,r)

                elif "google" in replay:
                    input(replay,r)

                elif "talk" in replay:
                    say("ok sir lets talk")
                    while True:
                        g = listen()
                        if "do you" in g:
                            say("i don't know sir")

                        elif "bye" in g or "exit" in g:
                            say("ok sir exiting talking mode")
                            break
                        elif "understood" in g or "understand" in g or "understanding" in g:
                            say("yes sir , i am understanding")

                        elif "i am angry" in g:
                            say("but why sir")

                        elif "i am angry because" in g:
                            say("ok sir , you should not be angry it is not good for health")

                        elif "i am upset" in g or "i am sad" in g:
                            say("but why sir , let me know")

                        elif "i am upset because" in g or "i am sad because" in g:
                            say("ok sir, you can tell me every thing like this to me , so that you will get releaf from this sadness")

                        elif "i am happy" in g:
                            say("sir thats really great , but why are you happy")

                        elif "i am happy because" in g:
                            say("ok sir , you should be always happy")
                        
                        elif g == "":
                            say("sir tell me something , you only told that lets talk")

                        else:
                            say("ok sir")

                elif "youtube" in replay:
                    input(replay,r)

                elif "typing" in replay:
                    say("yes sir i have turn on typing mode")
                    while True:
                        ca = listen()
                        if "close" in ca or "exit" in ca:
                            say("i have turned of typing mode")
                            break
                        else:
                            write(ca)

                elif "web" in replay:
                    input(replay,r)

                elif "app" in replay:
                    input(replay,r)

                elif "music" in replay:
                    non_input(replay)

                elif "shutdown" in replay:
                    non_input(replay)

                elif "cancel" in replay:
                    non_input(replay)

                elif "ip" in replay:
                    non_input(replay)

                elif "screenshot" in replay:
                    non_input(replay)

                elif "location" in replay:
                    non_input(replay)

                elif "guest" in replay:
                    non_input(replay)

                else:
                    say(replay)

while True:
    main()

