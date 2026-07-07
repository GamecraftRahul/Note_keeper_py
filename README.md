# 📝 Note Keeper

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green?style=for-the-badge)
![MySQL](https://img.shields.io/badge/Database-MySQL-orange?style=for-the-badge&logo=mysql)
![License](https://img.shields.io/badge/License-Educational-red?style=for-the-badge)

</p>

A lightweight and user-friendly **Note Keeper** desktop application developed using **Python**, **Tkinter**, and **MySQL**. The application enables users to create, store, and retrieve notes efficiently through an intuitive graphical user interface.

---

# 📖 Overview

The Note Keeper application serves as a personal digital notebook where users can:

- Create notes with a title and content
- Save notes into a MySQL database
- View all previously saved notes
- Open any saved note instantly
- Organize personal information in one place

This project is ideal for beginners learning **Python GUI Development** and **Database Connectivity**.

---

# ✨ Features

- 📝 Create new notes
- 💾 Save notes to MySQL database
- 📂 Load all saved notes
- 📖 Read previously stored notes
- 🎯 Simple and clean interface
- ⚡ Fast database operations
- 🖥️ Desktop application
- 🎨 Easy-to-use GUI

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3 | Programming Language |
| Tkinter | GUI Development |
| MySQL | Database |
| mysql-connector-python | Database Connectivity |

---

# 📂 Project Structure

```
Note_keeper_py-main/
│
├── README.md
│
└── Note Keeper App/
    ├── note keeper.py
    └── notes keeper DB.sql
```

---

# ⚙️ Requirements

- Python 3.9 or above
- MySQL Server
- pip

---

# 📦 Installation

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/Note_keeper_py.git
```

---

## 2. Navigate to the Project Folder

```bash
cd Note_keeper_py-main
```

---

## 3. Install Required Library

```bash
pip install mysql-connector-python
```

---

# 🗄️ Database Setup

### Create Database

```sql
CREATE DATABASE notekeeperdb;
```

---

### Import SQL File

Import the provided database file:

```
notes keeper DB.sql
```

using:

- MySQL Workbench
- phpMyAdmin
- MySQL Command Line

---

### Configure Database Connection

Open **note keeper.py** and update your MySQL credentials if necessary.

```python
host = "localhost"
user = "root"
password = "YOUR_PASSWORD"
database = "notekeeperdb"
```

---

# ▶️ Run the Application

```bash
cd "Note Keeper App"

python "note keeper.py"
```

---

# 🖥️ Application Workflow

```text
Start Application
        │
        ▼
Enter Note Title
        │
        ▼
Write Note Content
        │
        ▼
Click Save Note
        │
        ▼
Store in MySQL Database
        │
        ▼
Load Saved Notes
        │
        ▼
Select Note
        │
        ▼
View Complete Note
```

---

# 📊 Database Schema

Example table:

| Column | Description |
|---------|-------------|
| id | Unique Note ID |
| title | Note Title |
| content | Note Content |

---

# 📦 Dependencies

```
mysql-connector-python
tkinter (Built into Python)
```

---

# 🚀 Future Enhancements

- ✏️ Edit existing notes
- ❌ Delete notes
- 🔍 Search notes
- 📁 Categories & Tags
- ⭐ Favorite notes
- 📅 Date & Time stamps
- 📌 Pin important notes
- 📤 Export notes to PDF
- 📄 Export to TXT/Word
- ☁️ Cloud synchronization
- 🔒 Password protection
- 🌙 Dark Mode
- 🔄 Automatic backup
- 📋 Copy note to clipboard
- 🖼️ Rich text formatting
- 📎 Image attachment support

---

# 🎯 Learning Objectives

This project demonstrates:

- Python Programming
- Tkinter GUI Design
- Event Handling
- CRUD Operations
- MySQL Integration
- Database Connectivity
- Object-Oriented Programming
- Desktop Application Development

---

# 🤝 Contributing

Contributions are welcome!

1. Fork this repository
2. Create a new feature branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push to GitHub

```bash
git push origin feature-name
```

5. Create a Pull Request

---

# 👨‍💻 Author

**Rahul Kulkarni**

- GitHub: https://github.com/your-username

---

# 📄 License

This project is intended for **educational and learning purposes**.

You are free to use, modify, and improve the project for personal or academic use.

---

# ⭐ Support

If you found this project useful:

- ⭐ Star this repository
- 🍴 Fork the project
- 💡 Suggest new features
- 🐞 Report issues

Your support is greatly appreciated!

---

<p align="center">

**Made with ❤️ using Python, Tkinter & MySQL**

</p>
