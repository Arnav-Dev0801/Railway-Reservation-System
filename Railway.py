import tkinter as tk
from tkinter import messagebox
from collections import deque
import json
import os
from PIL import Image, ImageTk

BG_COLOR = "#121212"
CARD_COLOR = "#1e1e1e"
PRIMARY_COLOR = "#90caf9"
BUTTON_COLOR = "#2962ff"
BUTTON_TEXT_COLOR = "#ffffff"
TEXT_COLOR = "#e0e0e0"

MAX_SEATS = 5
DATA_FILE = "data.json"

confirmed = []
waiting = deque()
unique_id_counter = 1000

def save_data():
    data = {
        "confirmed": confirmed,
        "waiting": list(waiting),
        "unique_id_counter": unique_id_counter
    }
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def load_data():
    global confirmed, waiting, unique_id_counter

    if not os.path.exists(DATA_FILE):
        return

    try:
        with open(DATA_FILE, "r") as f:
            content = f.read().strip()
            if not content:
                return
            data = json.loads(content)

        confirmed = data.get("confirmed", [])
        waiting = deque(data.get("waiting", []))
        unique_id_counter = data.get("unique_id_counter", 1000)

    except (json.JSONDecodeError, ValueError):
        confirmed = []
        waiting = deque()
        unique_id_counter = 1000

def book_ticket_backend(name):
    global unique_id_counter
    unique_id_counter += 1

    passenger = {
        "uid": f"UID-{unique_id_counter}",
        "name": name
    }

    if len(confirmed) < MAX_SEATS:
        passenger["seat"] = len(confirmed) + 1
        confirmed.append(passenger)
        save_data()
        return f"Ticket CONFIRMED!\nUID: {passenger['uid']}\nSeat No: {passenger['seat']}"
    else:
        waiting.append(passenger)
        save_data()
        return f"All seats full.\nAdded to WAITING LIST.\nUID: {passenger['uid']}"

def cancel_ticket_backend(uid):
    for i in range(len(confirmed)):
        if confirmed[i]["uid"] == uid:
            cancelled = confirmed.pop(i)

            if waiting:
                new_passenger = waiting.popleft()
                new_passenger["seat"] = cancelled["seat"]
                confirmed.insert(i, new_passenger)

            for idx in range(len(confirmed)):
                confirmed[idx]["seat"] = idx + 1

            save_data()
            return f"Ticket cancelled for {cancelled['name']} (UID: {cancelled['uid']})"

    return "Unique ID not found."

def get_confirmed_text():
    if not confirmed:
        return "No confirmed passengers."
    return "\n".join(
        f"Seat {p['seat']} | UID: {p['uid']} | Name: {p['name']}"
        for p in confirmed
    )

def get_waiting_text():
    if not waiting:
        return "Waiting list is empty."
    return "\n".join(
        f"Position {i+1} | UID: {p['uid']} | Name: {p['name']}"
        for i, p in enumerate(waiting)
    )

def get_seat_status_text():
    return f"Seats Available: {MAX_SEATS - len(confirmed)} / {MAX_SEATS}"

def update_seat_status():
    seat_status_label.config(text=get_seat_status_text())

def gui_book_ticket():
    name = name_entry.get().strip()
    if not name:
        messagebox.showerror("Error", "Passenger name is required")
        return

    result = book_ticket_backend(name)
    messagebox.showinfo("Booking Status", result)
    name_entry.delete(0, tk.END)

    update_seat_status()
    gui_view_confirmed()

def gui_cancel_ticket():
    uid = uid_entry.get().strip()
    if not uid:
        messagebox.showerror("Error", "Enter Unique ID to cancel")
        return

    result = cancel_ticket_backend(uid)
    messagebox.showinfo("Cancellation Status", result)
    uid_entry.delete(0, tk.END)

    update_seat_status()
    gui_view_confirmed()

def gui_view_confirmed():
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, get_confirmed_text())

def gui_view_waiting():
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, get_waiting_text())

load_data()

root = tk.Tk()
root.title("Railway Reservation System")
root.geometry("560x560")
root.resizable(False, False)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(BASE_DIR, "Metro_Train_Animated.jpg")

bg_image = Image.open(IMAGE_PATH).resize((560, 560))
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(root, image=bg_photo)
bg_label.image = bg_photo
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

card = tk.Frame(root, bg=CARD_COLOR)
card.place(relx=0.5, rely=0.5, anchor="center", width=520, height=500)

tk.Label(
    card,
    text="Railway Reservation System",
    font=("Segoe UI", 20, "bold"),
    bg=CARD_COLOR,
    fg=PRIMARY_COLOR
).pack(pady=15)

seat_status_label = tk.Label(
    card,
    text=get_seat_status_text(),
    font=("Segoe UI", 11, "bold"),
    bg=CARD_COLOR,
    fg=PRIMARY_COLOR
)
seat_status_label.pack(pady=(0, 10))

input_frame = tk.Frame(card, bg=CARD_COLOR)
input_frame.pack(pady=10)

tk.Label(input_frame, text="Passenger Name", bg=CARD_COLOR, fg=TEXT_COLOR)\
    .grid(row=0, column=0, padx=10, pady=8)
name_entry = tk.Entry(input_frame, width=30)
name_entry.grid(row=0, column=1, padx=10, pady=8)

tk.Label(input_frame, text="Unique ID (Cancel)", bg=CARD_COLOR, fg=TEXT_COLOR)\
    .grid(row=1, column=0, padx=10, pady=8)
uid_entry = tk.Entry(input_frame, width=30)
uid_entry.grid(row=1, column=1, padx=10, pady=8)

def styled_button(parent, text, command):
    return tk.Button(
        parent,
        text=text,
        command=command,
        width=22,
        bg=BUTTON_COLOR,
        fg=BUTTON_TEXT_COLOR,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        cursor="hand2"
    )

button_frame = tk.Frame(card, bg=CARD_COLOR)
button_frame.pack(pady=10)

styled_button(button_frame, "Book Ticket", gui_book_ticket).grid(row=0, column=0, padx=10, pady=8)
styled_button(button_frame, "Cancel Ticket", gui_cancel_ticket).grid(row=0, column=1, padx=10, pady=8)
styled_button(button_frame, "View Confirmed", gui_view_confirmed).grid(row=1, column=0, padx=10, pady=8)
styled_button(button_frame, "View Waiting List", gui_view_waiting).grid(row=1, column=1, padx=10, pady=8)

tk.Label(card, text="System Output", bg=CARD_COLOR, fg=PRIMARY_COLOR)\
    .pack(pady=(10, 0))

output_box = tk.Text(
    card,
    height=10,
    width=60,
    bg="#0f0f0f",
    fg=TEXT_COLOR,
    insertbackground=TEXT_COLOR,
    relief="flat"
)
output_box.pack(pady=10)

root.mainloop()
