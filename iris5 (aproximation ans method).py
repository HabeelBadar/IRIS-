from Dictionary_Old import QnA
import difflib
import time

def slowprint(text):
    time.sleep(1)
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.05)

def frmtr(text):
    return text.strip().lower().replace("?", "").replace("!", "").replace(".", "")

def bot():
    name = ""
    while True:
        user_input = input("\nyou:\n ")
        msg = frmtr(user_input)


        name_question_match = difflib.get_close_matches(msg, ["what is my name"], n=1, cutoff=0.6)
        if name_question_match:
            if name == "":
                slowprint("iris:\n I do not know, what's your name? ")
                name = input("").strip()
                slowprint("iris:\n Okay, I'll remember.")
            else:
                slowprint(f"iris:\n Your name is {name}")
        else:
            matches = difflib.get_close_matches(msg, QnA.keys(), n=1, cutoff=0.6)
            if matches:
                slowprint(f"iris:\n {QnA[matches[0]]}")
            else:
                slowprint("iris:\n Sorry, I don't understand.")

bot()
