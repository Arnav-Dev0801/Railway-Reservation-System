# 🚆 Railway Reservation System (Python GUI)

A **GUI-based Railway Reservation System** built using **Python and Tkinter**, featuring **auto-generated unique IDs**, **waiting list management**, **persistent storage**, and a **modern dark-themed interface with a background image**.

This project simulates a real-world railway ticket booking workflow and is designed to be **simple, stable, and hackathon-ready**.

---

## ✨ Features

- 🎟️ **Ticket Booking System**
  - Automatically assigns seat numbers
  - Generates **unique passenger IDs**

- ⏳ **Waiting List Handling**
  - FIFO queue when seats are full
  - Auto-upgrade from waiting list on cancellation

- 🔄 **Auto Refresh**
  - Confirmed list updates automatically after every action

- 📊 **Live Seat Counter**
  - Displays available seats in real time

- 💾 **Persistent Storage**
  - Booking data is saved in a JSON file
  - Data reloads automatically on restart

- 🖥️ **Modern GUI**
  - Dark theme
  - Card-style layout
  - Background image support

---

## 🛠️ Technologies Used

- **Python 3**
- **Tkinter** – GUI framework
- **Pillow (PIL)** – Image handling
- **JSON** – Data persistence
- **Collections (`deque`)** – Waiting list queue

---

## 📁 Project Structure

```text
Hackathon/1st/
│
├── Railway_Design_1.py
├── data.json                # Auto-generated (persistent storage)
└── Metro_Train_Animated.jpg # Background image
