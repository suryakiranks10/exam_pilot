import json
from google import genai
import os

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def evaluate_answer(question, student_answer):

    prompt = f"""
    You are an exam evaluator.

    Question: {question.description}

    Expected Answer: {question.expected_answer}

    Student Answer: {student_answer}

    Maximum Marks: {question.max_mark}

    Evaluate the student's answer fairly.

    Return only JSON with these fields:
    mark, remark.

    Mark must be between 0 and {question.max_mark}.
    """

    response = client.models.generate_content(
        model="models/gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    result = json.loads(response.text)

    mark = float(result['mark'])

    if mark < 0 or mark > float(question.max_mark):
        raise ValueError("Invalid marks returned by Gemini.")

    return {
        'mark': mark,
        'remark': result['remark']
    }