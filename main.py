from math import floor
from tkinter import *

PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier New"

window = Tk()
window.title("Typing Speed Test")
window.config(padx=100, pady=50, bg=YELLOW)
timer: str | None = None
current_word: str | None = None
chars_completed = 0
sample_words: list[str] | None = None


def update_label(label_text):
    title.config(text=label_text)


def count_down(count):
    global timer
    minutes = floor(count / 60)
    seconds = count % 60
    timer_canvas.itemconfig(timer_text, text=f"{minutes:02}:{seconds:02}")
    if count > 0:
        timer = window.after(1000, count_down, count - 1)
    else:
        end_test()


def start_test():
    timer_amt = 60
    load_text()
    update_label("Test Underway")
    count_down(timer_amt)


def load_text():
    global current_word
    global sample_words
    with open("sample-text.txt") as sample_text:
        sample_contents = sample_text.read()
        sample_words = [word for word in sample_contents.split(' ') if len(word) >= 3]
        test_text.insert('1.0', " ".join(sample_words))
        current_word = sample_words[0]
        test_text.tag_add("highlightline", '1.0', f"1.{len(current_word)}")
        entry_field.focus_set()


def end_test():
    global chars_completed
    update_label("Test Complete")
    test_text.grid_forget()
    score_text.insert('1.0', f"WPM: {round(chars_completed / 5)}\nCPM: {chars_completed}")
    score_text.grid(column=1, row=1)


def check_word(_event):
    global chars_completed
    global current_word
    word_entered = entry_field.get().strip()
    if word_entered == current_word:
        chars_completed += len(word_entered)
        entry_field.delete(0, END)
        prev_word = sample_words.pop(0)
        current_word = sample_words[0]
        test_text.delete('1.0', f"1.{len(prev_word) + 1}")
        test_text.tag_add("highlightline", '1.0', f"1.{len(current_word)}")


title = Label(text="Typing Speed Test", bg=YELLOW, fg=RED, font=(FONT_NAME, 48, ""))
title.grid(column=1, row=0)

# TODO: Refactor to OOP
test_text = Text(width=72, height=3, bg="#fff", fg="#000", font=(FONT_NAME, 18, "normal"), wrap="word")
test_text.tag_configure("highlightline", font=(FONT_NAME, 18, "bold"))
test_text.grid(column=1, row=1)

score_text = Text(width=72, height=3, bg=YELLOW, fg="#000", font=(FONT_NAME, 18, "normal"), wrap="word", highlightthickness=0)

timer_canvas = Canvas(width=100, height=36, bg=YELLOW, highlightthickness=0)
timer_text = timer_canvas.create_text(50, 18, text="00:00", fill=RED, font=(FONT_NAME, 18, "normal"))
timer_canvas.grid(column=2, row=2)

entry_field = Entry(width=72, font=(FONT_NAME, 18, "normal"))
entry_field.bind('<space>', check_word)
entry_field.grid(column=1, row=2)

start = Button(text="Start", highlightthickness=0, command=start_test)
start.grid(column=0, row=2)

window.mainloop()
