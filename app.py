from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# In-memory storage
tasks = []
task_id_counter = 1

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    return jsonify({'tasks': tasks}), 200

@app.route('/api/tasks', methods=['POST'])
def create_task():
    global task_id_counter
    data = request.get_json()
    
    if not data or 'title' not in data or not data['title'].strip():
        return jsonify({'error': 'Title is required'}), 400
    
    new_task = {
        'id': task_id_counter,
        'title': data['title'].strip(),
        'completed': False,
        'created_at': datetime.now().isoformat()
    }
    tasks.append(new_task)
    task_id_counter += 1
    return jsonify(new_task), 201

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    task = next((t for t in tasks if t['id'] == task_id), None)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    
    data = request.get_json()
    if 'completed' in data:
        task['completed'] = bool(data['completed'])
    if 'title' in data and data['title'].strip():
        task['title'] = data['title'].strip()
    
    return jsonify(task), 200

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    global tasks
    task = next((t for t in tasks if t['id'] == task_id), None)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    
    tasks = [t for t in tasks if t['id'] != task_id]
    return jsonify({'message': 'Task deleted'}), 200

if __name__ == '__main__':
    # Add sample tasks
    tasks = [
        {'id': 1, 'title': '✨ Build Flask task manager', 'completed': False, 'created_at': datetime.now().isoformat()},
        {'id': 2, 'title': '🎨 Improve UI with animations', 'completed': True, 'created_at': datetime.now().isoformat()},
        {'id': 3, 'title': '🚀 Deploy to production', 'completed': False, 'created_at': datetime.now().isoformat()}
    ]
    task_id_counter = 4
    print("🚀 Flask server running on http://127.0.0.1:5000")
    app.run(host='127.0.0.1', port=5000, debug=True)