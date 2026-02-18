from fastapi import FastAPI

app = FastAPI()


students = [
    {"name": "John", "meal": "Vegetarian", "programme": "IT"},
    {"name": "Mary", "meal": "None", "programme": "Business"},
    {"name": "Sam", "meal": "Halal", "programme": "IT"},
    {"name": "Anna", "meal": "Vegetarian", "programme": "Business"},
]

@app.route('/stats')
def stats():
    meal_counts = {}
    programme_counts = {}

    for student in students:
        meal_counts[student["meal"]] = meal_counts.get(student["meal"], 0) + 1
        programme_counts[student["programme"]] = programme_counts.get(student["programme"], 0) + 1

    return jsonify({
        "meal_preferences": meal_counts,
        "programmes": programme_counts
    })

@app.route('/add/<int:a>/<int:b>')
def add(a, b):
    return jsonify({"result": a + b})

@app.route('/subtract/<int:a>/<int:b>')
def subtract(a, b):
    return jsonify({"result": a - b})

@app.route('/multiply/<int:a>/<int:b>')
def multiply(a, b):
    return jsonify({"result": a * b})

@app.route('/divide/<int:a>/<int:b>')
def divide(a, b):
    if b == 0:
        return jsonify({"error": "Cannot divide by zero"}), 400
    return jsonify({"result": a / b})

