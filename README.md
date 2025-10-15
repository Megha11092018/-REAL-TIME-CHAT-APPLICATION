# -REAL-TIME-CHAT-APPLICATION
The Real-Time Chat Application enables instant communication between users using Flask and Socket.IO. It supports live messaging, multiple users, and instant updates without page reloads, offering a simple and interactive chat experience through a web interface.


# 💬 Real-Time Chatbot

A **real-time web-based chat application** built using **Flask** and **Socket.IO**, enabling instant messaging between multiple users. This project demonstrates the use of **WebSockets** for live communication without needing page reloads.

---

## 📁 Project Structure

```
real_time_chatbot/
│
├── app.py                # Main Flask application
├── requirements.txt      # Python dependencies
├── README.md             # Project documentation
├── TODO.md               # Pending tasks or improvements
│
├── static/               # CSS, JS, and image files
│   ├── style.css
│   └── script.js
│
├── templates/            # HTML templates
│   └── index.html
│
└── venv/                 # Virtual environment (optional)
```

---

## ⚙️ Features

* 💬 Real-time messaging using Flask-SocketIO
* 👥 Supports multiple users in a shared chat room
* 🚀 Messages appear instantly without page reloads
* 🔔 User join and leave notifications
* 🎨 Simple, responsive web interface

---

## 🛠️ Installation and Setup

1. **Clone the repository:**

   ```bash
   git clone <your-repo-link>
   cd real_time_chatbot
   ```

2. **Create a virtual environment (optional but recommended):**

   ```bash
   python -m venv venv
   venv\Scripts\activate      # For Windows
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**

   ```bash
   python app.py
   ```

5. **Open in browser:**

   ```
   http://127.0.0.1:5000
   ```

---

## 🧩 How It Works

* The client connects to the Flask server through **Socket.IO**.
* When a user sends a message, it’s broadcast to all connected clients in real time.
* The UI dynamically updates without refreshing the page.

---

## 🚧 Future Enhancements

* ✅ User authentication system
* ✅ Private chat rooms
* ✅ Chat history persistence
* ✅ Emoji and media sharing support

---

## 🧑‍💻 Technologies Used

* **Backend:** Flask, Flask-SocketIO
* **Frontend:** HTML, CSS, JavaScript
* **Language:** Python 3.x


