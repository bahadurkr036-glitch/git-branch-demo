from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

db_path = os.path.join(os.path.dirname(__file__), 'todos.db')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + db_path
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    done = db.Column(db.Boolean, default=False)

@app.before_first_request
def create_db():
    db.create_all()

@app.route('/todos', methods=['GET'])
def get_todos():
    todos = Todo.query.order_by(Todo.id).all()
    return jsonify([{'id': t.id, 'title': t.title, 'done': t.done} for t in todos])

@app.route('/todos', methods=['POST'])
def add_todo():
    data = request.get_json() or {}
    title = data.get('title','').strip()
    if not title:
        return jsonify({'error':'title required'}), 400
    t = Todo(title=title)
    db.session.add(t)
    db.session.commit()
    return jsonify({'id':t.id,'title':t.title,'done':t.done}), 201

@app.route('/todos/<int:id>', methods=['PUT'])
def update_todo(id):
    t = Todo.query.get_or_404(id)
    data = request.get_json() or {}
    if 'title' in data:
        t.title = data['title']
    if 'done' in data:
        t.done = bool(data['done'])
    db.session.commit()
    return jsonify({'id':t.id,'title':t.title,'done':t.done})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
