from flask import Flask, render_template, request, jsonify
import json, os
from waitress import serve

app = Flask(__name__)
MEMORY_FILE = "memory.json"

# --- Работа с памятью ---
def load_memory():
    if not os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump({"results": []}, f, ensure_ascii=False, indent=2)
    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_memory(data):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

memory = load_memory()
if "results" not in memory:
    memory["results"] = []

# --- Главная страница ---
@app.route("/")
def index():
    return render_template("index.html")

# --- Получение всех результатов ---
@app.route("/get_results")
def get_results():
    return jsonify(memory)

# --- Отправка отзыва ---
@app.route("/submit_feedback", methods=["POST"])
def submit_feedback():
    data = request.json
    if not data:
        return jsonify({"status": "error", "message": "Нет данных"}), 400

    memory["results"].append(data)
    save_memory(memory)
    return jsonify({"status": "ok"})

# --- Запуск через Waitress ---
if __name__ == "__main__":
    serve(app, host="0.0.0.0", port=5000)
