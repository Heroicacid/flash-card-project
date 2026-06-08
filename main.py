from tkinter import *
import pandas
import random

from test import to_learn

BACKGROUND_COLOR = "#B1DDC6"
current_word = {}
to_learn = {}

#I did this without declaring another variable like original_data and went through the try and exceptions
#and it worked. no need to declare another variable and start to_learn as an empty dict, I guess.
try:
    data = pandas.read_csv("data/words_to_learn.csv")

except FileNotFoundError:
    original_data = pandas.read_csv("data/french_words.csv")
    to_learn = original_data.to_dict(orient= "records")

else:
    to_learn = data.to_dict(orient="records")




# Functions
def next_card():
    #we give the current card a random dict and then select which value of which key we want to show
    #we set the window.timer to a variable so we can cancel it after clicking the button and then set it to 3 secs again
    global current_word, flip_timer
    window.after_cancel(flip_timer)
    current_word = random.choice(to_learn)
    canvas.itemconfig(word, text=current_word["French"], fill= "black")
    canvas.itemconfig(title, text="French", fill= "black")
    canvas.itemconfig(canvas_image, image= front_card_img)

    #we set the timer to 3secs as a new flip_timer var (sort of...)
    flip_timer = window.after(3000, flip_card)




def flip_card():
    canvas.itemconfig(title, text="English", fill= "white")
    canvas.itemconfig(word, text=current_word["English"], fill= "white")
    canvas.itemconfig(canvas_image, image= back_card_img)


def is_known():
    to_learn.remove(current_word)
    words_to_learn = pandas.DataFrame(to_learn)
    words_to_learn.to_csv("data/words_to_learn.csv", index=False)
    next_card()


#Window
window = Tk()
window.title("Flashy")
window.config(padx= 50, pady= 50, bg= BACKGROUND_COLOR)
flip_timer = window.after(3000, flip_card)


#Canvas for image
canvas = Canvas(width= 800, height= 526)

front_card_img = PhotoImage(file= "images/card_front.png")
back_card_img = PhotoImage(file= "images/card_back.png")
canvas_image = canvas.create_image(400, 263, image= front_card_img)
title = canvas.create_text(400, 150, text= "Text", font= ("Arial", 40, "italic"))
word = canvas.create_text(400, 263, text= "Word", font= ("Arial", 60, "bold"))

canvas.config(bg= BACKGROUND_COLOR, highlightthickness= 0)

#we gave it a columnspan and, it fixed grid distortion of the x and check buttons
canvas.grid(column= 0, row= 0, columnspan= 2)

#x button
cross_img = PhotoImage(file= "images/wrong.png")
cross_button = Button(image= cross_img, highlightthickness= 0, command= next_card)
cross_button.grid(column=0, row= 1)

#check button
check_img = PhotoImage(file= "images/right.png")
check_button = Button(image= check_img, highlightthickness= 0, command= is_known)
check_button.grid(column= 1, row= 1)

#so everytime the program lunches, the first thing we see is the French word
next_card()














window.mainloop()