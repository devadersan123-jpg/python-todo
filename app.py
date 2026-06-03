from flask import Flask, request, redirect, render_template_string
from uuid import uuid4

app = Flask(__name__)
tasks = []

TEMPLATE = '''
<!doctype html>
<html>
<body>
  <h1>Todo</h1>
  <form method=post action=/add>
    <input name=task required> <button>Add</button>
  </form>
  <ul>
  {% for t in tasks %}
    <li>{{ t.task }} <a href=/delete/{{ t.id }}>[x]</a></li>
  {% endfor %}
  </ul>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(TEMPLATE, tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    text = request.form.get('task', '').strip()
    if text:
        tasks.append({'id': str(uuid4()), 'task': text})
    return redirect('/')

@app.route('/delete/<id>')
def delete(id):
    global tasks
    tasks = [t for t in tasks if t['id'] != id]
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
