from tkinter import *
import random
import os


window = Tk()

window.geometry("800x500")
window.title("Rock Paper Scissors")

frame = Frame(window, bg="light blue")
frame.place(relwidth=0.98, relheight=0.98, relx=0.01, rely=0.01)

name = Label(window, text="Rock Paper Scissors - Player vs Computer", font=("Arial", 20), bg="light blue")
name.place(relx=0.5, rely=0.1, anchor=CENTER)

label1 = Label(frame, text="Player", font=("Arial", 15), bg="light blue")
label1.place(relx=0.2, rely=0.3, anchor=CENTER)

label2 = Label(frame, text="VS", font=("Arial", 15), bg="light blue")
label2.place(relx=0.5, rely=0.3, anchor=CENTER)

label3 = Label(frame, text="Computer", font=("Arial", 15), bg="light blue")
label3.place(relx=0.8, rely=0.3, anchor=CENTER)

rock_png = PhotoImage(file="rock.png")
paper_png = PhotoImage(file="paper.png")
scissors_png = PhotoImage(file="scissors.png")

user_choice = Label(frame, image="", bg="light blue")
user_choice.place(relx=0.2, rely=0.5, anchor=CENTER)

computer_choice = Label(frame, image="", bg="light blue")
computer_choice.place(relx=0.8, rely=0.5, anchor=CENTER)

label4 = Label(frame, text="", font=("Arial", 15), bg="light blue", width=15, borderwidth=2, relief="solid")
label4.place(relx=0.5, rely=0.7, anchor=CENTER)


def Rock():
    user = "rock"
    computer = random.choice(["rock", "paper", "scissors"])
    user_choice.config(image=rock_png)

    if user == computer:
        label4.config(text="It's a tie!")
        computer_choice.config(image=rock_png)
    elif computer == "paper":
        label4.config(text="Computer wins!")
        computer_choice.config(image=paper_png)
    else:
        label4.config(text="You win!")
        computer_choice.config(image=scissors_png)

button1 = Button(frame, text="Rock", font=("Arial", 15), bg="light blue", command=Rock)
button1.place(relx=0.2, rely=0.9, anchor=CENTER)

def Paper():
    user = "paper"
    computer = random.choice(["rock", "paper", "scissors"])
    user_choice.config(image=paper_png)

    if user == computer:
        label4.config(text="It's a tie!")
        computer_choice.config(image=paper_png)
    elif computer == "scissors":
        label4.config(text="Computer wins!")
        computer_choice.config(image=scissors_png)
    else:
        label4.config(text="You win!")
        computer_choice.config(image=rock_png)

button2 = Button(frame, text="Paper", font=("Arial", 15), bg="light blue", command=Paper)
button2.place(relx=0.5, rely=0.9, anchor=CENTER)

def Scissors():
    user = "scissors"
    computer = random.choice(["rock", "paper", "scissors"])
    user_choice.config(image=scissors_png)

    if user == computer:
        label4.config(text="It's a tie!")
        computer_choice.config(image=scissors_png)
    elif computer == "rock":
        label4.config(text="Computer wins!")
        computer_choice.config(image=rock_png)
    else:
        label4.config(text="You win!")
        computer_choice.config(image=paper_png)

button3 = Button(frame, text="Scissors", font=("Arial", 15), bg="light blue", command=Scissors)
button3.place(relx=0.8, rely=0.9, anchor=CENTER)


window.mainloop()