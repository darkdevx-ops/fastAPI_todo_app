# 📝 Todo API

## 📌 Description

This is a simple Todo API built using **FastAPI** and **SQLAlchemy**. It allows users to create, read, update, and delete todo items. The project demonstrates how to build a RESTful API with proper structure, validation, and database integration.

---

## 🚀 Features

- Create new todo items
- View all todos
- Get a single todo by ID
- Update existing todos
- Delete todos (soft delete)
- Get all deleted todos
- Restore deleted todo by ID
- Permanent delete todos (manually)
- Permanent delete todos (automatically after 'x' days)
- Database integration using SQLAlchemy

---

## 🛠️ Tech Stack

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- Uvicorn

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/darkdevx-ops/fastAPI_todo_app.git
cd FastAPI-Todo
```

### 2. Create virtual environment

```bash
python -m venv venv
```

Activate environment:

- Windows:

```bash
venv\Scripts\activate
```

- Linux/Mac:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy pydantic python-dotenv apscheduler
```

---

## ▶️ Usage

Run the application using:

```bash
uvicorn app.main:app --reload
```

Open in browser:

```
http://127.0.0.1:8000
```

---

## 📖 API Endpoints

| Method | Endpoint                        | Description                                |
| ------ | ------------------------------- | ------------------------------------------ |
| GET    | /tasks                          | Get all todos                              |
| GET    | /tasks/{task_id}                | Get todo by ID                             |
| POST   | /tasks                          | Create a new todo                          |
| PUT    | /tasks/{task_id}                | Update a todo                              |
| PUT    | /tasks/{task_id}/task-completed | Mask a todo as completed                   |
| DELETE | /tasks/{task_id}                | Delete a todo by ID (soft delete)          |
| DELETE | /tasks/{task_id}/permanent      | Delete a soft deleted todo permanently     |
| GET    | /trash                          | Get all deleted todos (soft deleted todos) |
| DELETE | /tasks/{task_id}                | Delete a todo (soft delete)                |
| PUT    | /tasks/{task_id}/restore        | Restore soft deleted todos                 |

---

## 🧪 Example Request

```json
{
  "task": "Complete project",
  "description": "Finish FastAPI Todo App",
  "status": "pending"
}
```

---

## 🗄️ Database

This project uses **PostgreSQL** by default.

You can change the database URL in:

```
app/db.py
```

Example:

```python
DATABASE_URL = "postgresql://username:password@localhost:5432/Table_Name"
```

---

## 📂 Project Structure

```
.
├── app/
│   ├── main.py
│   ├── db.py
│   ├── model.py
│   ├── db_model.py
│   └── crudOperation.py
└── README.md
```

---

## 🤝 Contributing

Contributions are welcome. You can fork the project and submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.
