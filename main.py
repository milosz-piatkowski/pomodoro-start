from tkinter import *
import math

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
rep = 0
timer = None
def reset():
    global rep
    rep = 0
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    check_mark.config(text="")
    text.config(text="Timer",fg=GREEN)

def start_cound_down():
    global rep
    rep += 1
    SHORT_BREAK_SEC = 5*60
    LONG_BREAK_SEC = 20*60
    WORK_SEC = 25*60
    if rep % 2 == 0 and rep !=8:
        count_down(SHORT_BREAK_SEC)
        text.config(text="Break", fg=PINK)

    elif rep == 8:
        count_down(LONG_BREAK_SEC)
        text.config(text="Break", fg=RED)
    else:
        count_down(WORK_SEC)
        text.config(text="Work", fg=GREEN)
def count_down(count):
    global rep
    minute = math.floor(count / 60)
    seconds = count % 60
    if seconds == 0:
        seconds = "00"
    elif seconds < 10:
        seconds = f"0{seconds}"
    if count >= 0:
        global timer
        canvas.itemconfig(timer_text, text=f"{minute}:{seconds}")
        timer=window.after(1000,count_down,count-1)
    else:
        start_cound_down()
        mark = ""
        for i in range(math.floor(rep/2)):
            mark += "✔"
        check_mark.config(text=mark)




window = Tk()
window.title("Pomadoro")

window.config(pady=50,padx=100, bg=YELLOW)


text = Label(text="Timer", fg=GREEN, font=(FONT_NAME, 40, "bold"), bg=YELLOW)
text.grid(column=1,row=0)

canvas = Canvas(width=200,height=224, bg=YELLOW, highlightthickness=0)
image = PhotoImage(file="tomato.png")
canvas.create_image(100,112,image=image)
timer_text =canvas.create_text(100,130, text="00:00", font=(FONT_NAME,35,"bold"), fill="white")
canvas.grid(column=1,row=1)

start_button = Button(text="Start", bg=GREEN, fg=RED, font=(FONT_NAME,11,"bold"), command=start_cound_down)

start_button.grid(column=0,row=2)
reset_button = Button(text="Reset", bg=GREEN, fg=RED, font=(FONT_NAME,11,"bold"), command=reset)
reset_button.grid(column=3,row=2)

check_mark = Label(fg=GREEN, font=(FONT_NAME, 30, "bold"), bg=YELLOW)
check_mark.grid(column=1,row=3)



window.mainloop()