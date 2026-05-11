from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

# Эта функция делает переменную 'year' доступной во всех шаблонах сразу
@app.context_processor
def inject_year():
    return {'year': datetime.now().year}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/tasks')
def tasks():
    return render_template('tasks.html')

@app.route('/location')
def location():
    return render_template('location.html')

@app.route('/media')
def media():
    return render_template('media.html')

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=8080)