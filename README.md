# 📝 To-Do Bot (Telegram Bot using Aiogram Dialog)

A Telegram bot that allows users to **add, view, complete, and delete tasks**, as well as browse **completed task history** — built with [aiogram](https://docs.aiogram.dev) and [aiogram-dialog](https://github.com/Tishka17/aiogram_dialog).

---

## 🚀 Features
- ➕ **Add new tasks** with title, optional time, and reason.  
- 👀 **View active tasks** in a structured menu.  
- ✅ **Mark tasks as completed** or 🗑️ **delete tasks**.  
- 📜 **View task history** (completed or deleted).  
- 🔁 Smooth step-by-step dialogs powered by `aiogram-dialog`.  
- 🧭 Simple navigation between windows (Menu, Add, Show, History).  

---

## 🧩 Project Structure
```
project/
│
├── handlers/
│   ├── add_handlers.py
│   ├── show_handlers.py
│   ├── history_handlers.py
│
├── getters/
│   ├── tasks.py
│   ├── history.py
│
├── states/
│   ├── add_state.py
│   ├── show_state.py
│   ├── history_state.py
│   ├── menu_start_state.py
│
├── dialogs/
│   ├── add_task_dialog.py
│   ├── show_tasks_dialog.py
│   ├── history_dialog.py
│   ├── main_dialog.py
│
├── bot.py
└── README.md
```

---

## ⚙️ Installation and Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/yourusername/todo-bot.git
cd todo-bot
```

### 2️⃣ Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate   # On Windows
# or
source venv/bin/activate  # On macOS/Linux
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

*(If you don’t have a `requirements.txt`, create one with the following content):*
```
aiogram==3.*
aiogram-dialog==2.*
```

---

## 🔑 Configuration
Create a `.env` file (or edit your config) and add:
```
BOT_TOKEN=your_telegram_bot_token_here
```

---

## ▶️ Running the bot
```bash
python bot.py
```

Your bot will start and register the dialogs:
- `main_dialog` — main menu  
- `add_task_dialog` — add a new task  
- `show_tasks_dialog` — show active tasks  
- `history_dialog` — view completed/deleted tasks  

---

## 🧠 How It Works
The bot uses **`aiogram-dialog`** to manage complex multi-step user flows:
- Each “Window” represents one screen or step in the conversation.
- Each “Dialog” combines multiple windows into a flow.
- Handlers process user input, e.g.:
  - `handle_title_msg()` → saves task title  
  - `handle_time_msg()` → saves optional time  
  - `handle_confirm_btn()` → confirms and stores the task  

Tasks are fetched dynamically using getters like `show_task_getter` or `show_completed_getter`.

---

## 🧰 Commands Overview
| Command | Description |
|----------|--------------|
| /start | Open main menu |
| Add task | Create a new task |
| Show tasks | Display current tasks |
| History | View completed/deleted tasks |

---

## 🧑‍💻 Author
Created with ❤️ using Python and Aiogram Dialog.
