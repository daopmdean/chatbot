import requests

BASE_URL = "http://127.0.0.1:5000/todos"

def get_all_todos():
    response = requests.get(BASE_URL)
    if response.status_code == 200:
        return response.json()
    else:
        return f"Error: {response.status_code}"

def get_todo(todo_id):
    response = requests.get(f"{BASE_URL}/{todo_id}")
    if response.status_code == 200:
        return response.json()
    else:
        return f"Error: {response.status_code}"

def create_todo(task):
    response = requests.post(BASE_URL, json={"task": task})
    if response.status_code == 201:
        return response.json()
    else:
        return f"Error: {response.status_code}"

def update_todo(todo_id, task):
    response = requests.put(f"{BASE_URL}/{todo_id}", json={"task": task})
    if response.status_code == 201:
        return response.json()
    else:
        return f"Error: {response.status_code}"

def delete_todo(todo_id):
    response = requests.delete(f"{BASE_URL}/{todo_id}")
    if response.status_code == 204:
        return "Todo deleted successfully."
    else:
        return f"Error: {response.status_code}"

if __name__ == "__main__":
    # Get all todos
    print("All Todos:", get_all_todos())

    # Create a new todo
    new_todo = create_todo("new task")
    print("Created Todo:", new_todo)

    # Get a specific todo
    todo_id = "todo4"  # replace with the actual ID after creation
    print(f"Todo {todo_id}:", get_todo(todo_id))

    # Update a todo
    updated_todo = update_todo(todo_id, "updated task")
    print(f"Updated Todo {todo_id}:", updated_todo)

    # Delete a todo
    print(f"Deleting Todo {todo_id}:", delete_todo(todo_id))

    # Get all todos again to see changes
    print("All Todos after deletion:", get_all_todos())
