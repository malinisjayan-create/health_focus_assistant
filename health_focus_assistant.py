import tkinter as tk
from tkinter import messagebox

def save_habits():
    water = water_entry.get()
    exercise = exercise_entry.get()
    study = study_entry.get()
    mood = mood_entry.get()
    with open("habits.txt", "a") as f:
        f.write(f"Water: {water}, Exercise: {exercise}, Study: {study}, Mood: {mood}\n")
    messagebox.showinfo("Saved", "Your daily habits are saved!")

def view_history():
    try:
        with open("habits.txt", "r") as f:
            history = f.read()
        if history:
            messagebox.showinfo("History", history)
        else:
            messagebox.showinfo("History", "No habits recorded yet.")
    except FileNotFoundError:
        messagebox.showinfo("History", "No habits recorded yet.")

root = tk.Tk()
root.title("Personal Health & Focus Assistant")
root.geometry("400x400")

tk.Label(root, text="Water Intake (cups):").pack()
water_entry = tk.Entry(root)
water_entry.pack()

tk.Label(root, text="Exercise (minutes):").pack()
exercise_entry = tk.Entry(root)
exercise_entry.pack()

tk.Label(root, text="Study (minutes):").pack()
study_entry = tk.Entry(root)
study_entry.pack()

tk.Label(root, text="Mood (Happy/Sad/Neutral):").pack()
mood_entry = tk.Entry(root)
mood_entry.pack()

tk.Button(root, text="Save Habits", command=save_habits).pack(pady=5)
tk.Button(root, text="View History", command=view_history).pack(pady=5)

root.mainloop()