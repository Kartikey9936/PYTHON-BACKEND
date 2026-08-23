from flask import Flask,render_template
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)


app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todo.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=False, nullable=False)




with app.app_context():
    db.create_all()


@app.route('/')
def hello():
    todo = Todo(name="John Doe", email="my@gmail.com")
    db.session.add(todo)
    db.session.commit()
    all_todos = Todo.query.all()

    return render_template('index.html', all_todos=all_todos)

@app.route('/show')
def show_todos():
    all_todos = Todo.query.all()

    
if __name__ == '__main__':
    app.run(debug=True)
