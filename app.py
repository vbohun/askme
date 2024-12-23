from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Налаштування для SQLite бази даних
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ideas.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Ініціалізація SQLAlchemy
db = SQLAlchemy(app)

# Модель для непідтверджених ідей
class PendingIdea(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)

# Модель для підтверджених ідей
class Idea(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)

# Створення таблиць в базі даних
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    """Головна сторінка з випадковою ідеєю."""
    idea = Idea.query.order_by(db.func.random()).first()  # Вибір випадкової ідеї
    return render_template('index.html', idea=idea)

@app.route('/add', methods=['GET', 'POST'])
def add_idea():
    """Сторінка для додавання нових ідей."""
    if request.method == 'POST':
        new_idea = request.form['idea']
        # Додаємо нову ідею до таблиці PendingIdea
        pending_idea = PendingIdea(content=new_idea)
        db.session.add(pending_idea)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_idea.html')

@app.route('/admin')
def admin():
    """Сторінка для перегляду непідтверджених ідей."""
    pending_ideas = PendingIdea.query.all()
    return render_template('admin.html', pending_ideas=pending_ideas)

@app.route('/approve/<int:idea_id>')
def approve_idea(idea_id):
    """Підтвердити ідею і перенести її в основну таблицю."""
    idea = PendingIdea.query.get_or_404(idea_id)
    # Переміщаємо ідею в основну таблицю
    new_idea = Idea(content=idea.content)
    db.session.add(new_idea)
    db.session.delete(idea)
    db.session.commit()
    return redirect(url_for('admin'))

@app.route('/reject/<int:idea_id>')
def reject_idea(idea_id):
    """Відхилити ідею і видалити її з черги."""
    idea = PendingIdea.query.get_or_404(idea_id)
    db.session.delete(idea)
    db.session.commit()
    return redirect(url_for('admin'))

if __name__ == '__main__':
    app.run(debug=True)
