# 📇 Contact Management System

## 📌 Project Overview

This is a **Python-based Contact Management System** that allows users to store, manage, and organize contact details efficiently.
The project uses a **dictionary data structure** for fast access and a **JSON file** for permanent data storage.

---

## 🚀 Features

* ➕ Add new contacts with validation
* 🔍 Search contacts (supports partial name matching)
* ✏️ Update existing contact details
* ❌ Delete contacts with confirmation
* 📋 Display all saved contacts
* 💾 Automatic data saving using JSON file
* 🛡️ Input validation and error handling
* 📂 Persistent storage (data remains after program restart)

---

## 🧠 Concepts Used

* Python Functions (modular programming)
* Dictionaries (key-value data storage)
* File Handling (read/write JSON)
* Exception Handling (try-except)
* String Methods (cleaning and formatting input)
* Loops & Conditional Statements

---

## 📁 Project Structure

```
week3-contact-manager/
│── contacts_manager.py      # Main program file
│── contacts_data.json       # Stores contact data
│── test_contacts.py         # Basic testing file
│── README.md                # Project documentation
│── requirements.txt         # Dependencies (none required)
└── .gitignore               # Ignored files
```

---

## ⚙️ How to Run the Project

### 🔹 Step 1: Install Python

Make sure Python is installed on your system.

### 🔹 Step 2: Open Project Folder

Open the folder in VS Code or terminal.

### 🔹 Step 3: Run the Program

```
python contacts_manager.py
```

---

## 🖥️ Sample Menu

```
===== Contact Manager =====
1. Add Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. Display All
6. Exit
```

---

## 📊 Data Storage Format (JSON)

Contacts are stored in the following format:

```
{
    "Sourabh": {
        "phone": "9876543210",
        "email": "sourabh@gmail.com",
        "address": "Bhopal"
    }
}
```

---

## 🧪 Testing

Run the test file:

```
python test_contacts.py
```

---

## ⚠️ Validations Implemented

* Name cannot be empty
* Phone number must be numeric and at least 10 digits
* Duplicate contacts are not allowed

---

## 🔮 Future Enhancements

* GUI version using Tkinter
* Search by phone number
* Email validation improvement
* Contact categories (Friends, Family, Work)
* Export contacts to CSV file
* Backup and restore feature

---

## 👨‍💻 Author

Sourabh Umre

---

## 📌 Note

This project is created for learning purposes and demonstrates basic Python concepts like file handling, data structures, and modular programming.
