from flask import Flask, jsonify, request


def create_app():
    app = Flask(__name__)
    todos = []
    counter = {"next_id": 1}
    @app.get("/")
    def index():
        return app.send_static_file("index.html")
    @app.get("/health")
    def health():
        return {"status":"ok"}
    @app.get("/api/todos")
    def list_todos():
        return jsonify(todos)
    @app.post("/api/todos")
    def add_todo():
        data = request.get_json(silent=True) or {}
        title = str(data.get("title", "")).strip()
        if not title:
            return{"error": "title is required"}, 400
        todo = {"id": counter["next_id"], "title": title, "done": False}
        counter["next_id"] += 1
        todos.append(todo)
        return todo, 201
    @app.patch("/api/todos/<int:todo_id>")
    def toggle_todo(todo_id):
        for todo in todos:
            if todo["id"] == todo_id:
                todo["done"] = not todo["done"]
            return todo
        return {"error": "not found"}, 404
    @app.delete("/api/todos/<int:todo_id>")
    def delete_todo(todo_id):
        for todo in todos:
            if todo["id"] == todo_id:
                todos.remove(todo)
            return "", 204
        return {"error": "not found"}, 404
    return app
app = create_app()
if __name__ == "__main__":
    app.run(debug=True, port=8000)