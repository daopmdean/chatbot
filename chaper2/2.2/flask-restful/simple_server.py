from flask import Flask, jsonify, request, abort

app = Flask(__name__)

TODOS = {
    'todo1': {'task': 'build an API'},
    'todo2': {'task': '?????'},
    'todo3': {'task': 'profit!'},
}

def abort_if_todo_doesnt_exist(todo_id):
    if todo_id not in TODOS:
        abort(404, description="Todo {} doesn't exist".format(todo_id))

@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(TODOS)

@app.route('/todos', methods=['POST'])
def create_todo():
    if not request.json or 'task' not in request.json:
        abort(400, description="Invalid request. Must include 'task'.")
    todo_id = int(max(TODOS.keys()).lstrip('todo')) + 1
    todo_id = 'todo%i' % todo_id
    TODOS[todo_id] = {'task': request.json['task']}
    return jsonify(TODOS[todo_id]), 201

@app.route('/todos/<todo_id>', methods=['GET'])
def get_todo(todo_id):
    abort_if_todo_doesnt_exist(todo_id)
    return jsonify(TODOS[todo_id])

@app.route('/todos/<todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    abort_if_todo_doesnt_exist(todo_id)
    del TODOS[todo_id]
    return '', 204

@app.route('/todos/<todo_id>', methods=['PUT'])
def update_todo(todo_id):
    abort_if_todo_doesnt_exist(todo_id)
    if not request.json or 'task' not in request.json:
        abort(400, description="Invalid request. Must include 'task'.")
    TODOS[todo_id] = {'task': request.json['task']}
    return jsonify(TODOS[todo_id]), 201

if __name__ == '__main__':
    app.run(debug=True)
