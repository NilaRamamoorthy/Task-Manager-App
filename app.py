from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# In-memory task store
tasks = [
    {"id": 1, "title": "Complete Flask project"},
    {"id": 2, "title": "Review Python notes"},
]

# Home page (renders with Jinja2)
@app.route("/")
def index():
    return render_template("index.html", tasks=tasks)

# API - Get tasks
@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)

# API - Add task
@app.route("/api/tasks", methods=["POST"])
def add_task():
    data = request.get_json()
    if not data or "title" not in data:
        return jsonify({"error": "Invalid data"}), 400
    
    new_id = tasks[-1]["id"] + 1 if tasks else 1
    new_task = {"id": new_id, "title": data["title"]}
    tasks.append(new_task)
    return jsonify(new_task), 201

# API - Delete task
@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    global tasks
    tasks = [task for task in tasks if task["id"] != task_id]
    return jsonify({"message": "Task deleted"}), 200

if __name__ == "__main__":
    app.run(debug=False)
