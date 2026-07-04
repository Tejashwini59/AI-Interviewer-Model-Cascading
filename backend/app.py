from flask import Flask, request, jsonify
from flask_cors import CORS
import time

from models import client, FAST_MODEL, COMPLEX_MODEL
from router import classify_question

from tools.question_generator import get_question
from tools.answer_evaluator import evaluate_answer
from tools.score_calculator import extract_score

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return "AI Interviewer Backend is Running"


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()
    user_message = data.get("message", "").strip()

    try:

        # -------------------------------
        # Start Interview
        # -------------------------------
        if user_message.lower() == "start python interview":

            question = get_question(0)

            return jsonify({
                "answer": question["question"],
                "model": "Question Generator",
                "question_type": "Interview",
                "response_time": "0 sec"
            })

        # -------------------------------
        # Model Cascading
        # -------------------------------
        decision = classify_question(user_message)

        # Select Model
        if decision["model"] == "FAST":
            selected_model = FAST_MODEL
        else:
            selected_model = COMPLEX_MODEL

        # Measure Response Time
        start = time.time()

        response = client.chat.completions.create(
            model=selected_model,
            messages=[
                {
                    "role": "user",
                    "content": user_message
                }
            ]
        )

        end = time.time()

        return jsonify({
            "answer": response.choices[0].message.content,
            "model": selected_model,
            "question_type": decision["type"],
            "response_time": f"{round(end - start, 2)} sec"
        })

    except Exception as e:
        import traceback
        traceback.print_exc()

        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)