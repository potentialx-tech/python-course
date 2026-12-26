# Pomodoro: 25 minutes of work and 5 of rest
import tkinter as tk
from tkinter import ttk

WORK = 25 * 60
REST = 5 * 60
MEDIUM = ("Helvetica", 18)
LARGE = ("Helvetica", 48)


class Pomodoro:
    def __init__(self, window):
        self.window = window
        self.remaining = WORK
        self.working = True
        self.running = False
        self.cycles = 0
        window.title("Pomodoro")

        self.status = ttk.Label(window, text="Work", font=MEDIUM)
        self.status.grid(row=0, column=0, columnspan=3, pady=10)
        self.clock = ttk.Label(window, font=LARGE)
        self.clock.grid(row=1, column=0, columnspan=3, padx=30)
        buttons = [("Start", self.start), ("Pause", self.pause),
                   ("Reset", self.reset)]
        for column, (text, function) in enumerate(buttons):
            button = ttk.Button(window, text=text, command=function)
            button.grid(row=2, column=column, padx=5, pady=15)
        self.show()

    def show(self):
        minutes, seconds = divmod(self.remaining, 60)
        self.clock.config(text=f"{minutes:02d}:{seconds:02d}")

    def start(self):
        if not self.running:
            self.running = True
            self.pending = self.window.after(1000, self.tick)

    def pause(self):
        if self.running:
            self.window.after_cancel(self.pending)
            self.running = False

    def reset(self):
        self.pause()
        self.working = True
        self.remaining = WORK
        self.status.config(text="Work")
        self.show()

    def tick(self):
        if self.remaining == 0:
            self.switch_phase()
        else:
            self.remaining -= 1
        self.show()
        self.pending = self.window.after(1000, self.tick)

    def switch_phase(self):
        self.window.bell()
        if self.working:
            self.cycles += 1
            self.remaining = REST
            self.status.config(text=f"Break · {self.cycles} done")
        else:
            self.remaining = WORK
            self.status.config(text="Work")
        self.working = not self.working


window = tk.Tk()
Pomodoro(window)
window.mainloop()
