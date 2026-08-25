# Flask Basic Routes App

A simple web application built with **Flask** in Python demonstrating how to set up basic routes and handle dynamic URL parameters.

---

##  Available Endpoints

| Route | Description | Example URL | Expected Output |
| :--- | :--- | :--- | :--- |
| `/` | Root page | `http://127.0.0.1:5000/` | `Hello World!` |
| `/champion` | Champion page | `http://127.0.0.1:5000/champion` | `Champion!` |
| `/say/<name>` | Dynamic name greeting | `http://127.0.0.1:5000/say/alex` | `Hi Alex!` |
| `/repeat/<num>/<word>` | Repeats a word *N* times | `http://127.0.0.1:5000/repeat/3/hello` | `hello hello hello ` |

---

##  How to Run Locally

### 1. Prerequisites
Make sure you have **Python** installed on your system.

### 2. Install Dependencies
Install Flask using pip:
```bash
pip install flask# Understanding-Routing
Understanding Routing assignments
