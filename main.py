from fastapi import FastAPI, Depends, HTTPException, status
from database import get_db_connection, create_tables
from pydantic import BaseModel, Field
from fastapi.security import APIKeyHeader

app = FastAPI()

API_KEY = "taskfocus-secret-key"
api_key_header = APIKeyHeader(name = "X-API-Key")

def verify_api_key(api_key: str = Depends(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = "Invalid or missing API Key"
            )

class TaskCreate(BaseModel):
    title: str = Field(..., min_length = 1, max_length = 100)

create_tables() # for creating a table in the database in case it hasn't already been created


@app.get("/")
def home():
    return {"message": "Welcome to TaskFocus API"}


@app.post("/tasks") # for creating tasks
def create_task(task: TaskCreate,
                api_key: str = Depends(verify_api_key)
):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tasks (title, completed) VALUES (?, 0)",
        (task.title,)
    )
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()
    return {
        "id": task_id,
        "title": task.title,
        "completed": False
    }


@app.get("/tasks") # for viewing tasks
def get_tasks(api_key: str = Depends(verify_api_key)):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()
    conn.close()
    return [
        {
            "id": task["id"],
            "title": task["title"],
            "completed": bool(task["completed"])
        }
        for task in tasks
    ]


@app.put("/tasks/{task_id}/complete") # for marking a task as completed
def complete_task(task_id: int,
                  api_key: str = Depends(verify_api_key)
):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tasks SET completed = 1 WHERE id =?",
        (task_id,)
    )
    conn.commit()

    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    task = cursor.fetchone()
    conn.close()

    if task:
        return{
            "id": task["id"],
            "title": task["title"],
            "completed": bool(task["completed"])
        }
    else:
        return{"error": "Task not found"}


@app.delete("/tasks/{task_id}") # for deleting a task by its id
def delete_task(task_id: int,
                api_key: str = Depends(verify_api_key)
):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return {"message": f"Task {task_id} deleted successfully" }