from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

todos = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/todos', methods=['GET'])
def get_todos():
    return jsonify(todos)

@app.route('/api/todos', methods=['POST'])
def add_todo():
    data = request.get_json()
    task = data.get('task')
    if task:
        todos.append(task)
    return jsonify(todos)

@app.route('/api/todos/<int:index>', methods=['DELETE'])
def delete_todo(index):
    if 0 <= index < len(todos):
        todos.pop(index)
    return jsonify(todos)

if __name__ == '__main__':
    app.run(debug=True)
