from tkinter import *
import winsound

SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 30
WORK_MIN = 25

FONT = "Courier"
GREEN = "#DBFFCB"
BLUE = "#BEE4D0"
RED = "#FF6363"
reps = 0
timer_id = None


def load_past_period(filename):
    try:
        period = open(filename, "r").read()
    except FileNotFoundError:
        period = None
    return int(period) if period else 6
# ================================= COUNT DOWN MECHANISM ================================= #
def update_timer(seconds):
    minutes = seconds // 60
    sec = seconds % 60
    canvas.itemconfig(cur_time, text=f"{minutes:02}:{sec:02}")

def complete_a_pomodoro():
    checkmarks.config(text=checkmarks.cget("text") + "✔️")

def count_down(seconds):
    global timer_id
    update_timer(seconds)

    if current_period - seconds == 3:
        window.after(300, window.withdraw)
    elif seconds <= 3:
        window.deiconify()

    if seconds > 0:
        timer_id = canvas.after(1000, count_down, seconds - 1)
    else:
        if reps % 2 != 0:
            complete_a_pomodoro()
        window.after(400, update_all_after_a_period)

def update_period():
    global current_period
    if reps % 2 != 0:
        if reps % 7 == 0:
            # current_period = LONG_BREAK_MIN * 60
            current_period = 10
        else:
            # current_period = SHORT_BREAK_MIN * 60
            current_period = 5
    else:
        # current_period = WORK_MIN * 60
        current_period = 8


def update_all_after_a_period():
    winsound.PlaySound("owin31.wav", winsound.SND_FILENAME)
    update_period()
    update_timer(current_period)
    update_timer_label()


def update_timer_label():
    if current_period == 10 or current_period == 5:
        timer_label.config(text="Break")
    else:
        timer_label.config(text="Work")

def start_timer():
    global reps
    reps += 1
    count_down(current_period)


def reset_timer():
    global timer_id
    canvas.after_cancel(timer_id)
    timer_id = None

    global reps, current_period
    reps = 0
    current_period = 4
    update_timer(current_period)
    checkmarks.config(text="")
    update_timer_label()

current_period = load_past_period("stop_at_period.txt")

window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=GREEN)

canvas = Canvas(width=202, height=224)
canvas.config(bg=GREEN, highlightthickness=0)
tomato_image = PhotoImage(file="tomato.png")
canvas.create_image(102, 112, image=tomato_image)
cur_time = canvas.create_text(102, 130, text="00:00", fill="white", font=(FONT, 35, "bold"))
update_timer(current_period)
canvas.grid(column=1, row=1)


timer_label = Label(text="Timer", foreground=RED, bg=GREEN, font=(FONT, 50))
update_timer_label()
timer_label.grid(column=1, row=0)

start_button = Button(text="Start", command=start_timer)
start_button.grid(column=0, row=2)

checkmarks = Label(text="", fg=RED, bg=GREEN, font=10)
checkmarks.grid(column=1, row=3)


reset_button = Button(text="Reset", command=reset_timer)
reset_button.grid(column=2, row=2)


window.mainloop()