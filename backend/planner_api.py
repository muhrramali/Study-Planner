from flask import Flask, request, jsonify
from gpt_syllabus_parser import parse_syllabus
from rl_scheduler import StudyPlannerRL

app = Flask(__name__)

@app.route("/generate", methods=["POST"])
def generate_plan():
    data = request.get_json()
    syllabus = data["syllabus"]
    days = data["days"]
    priority_subjects = data["priorities"]

    parsed_plan = parse_syllabus(syllabus, days, priority_subjects)
    parsed_topics = [line.strip("- ") for line in parsed_plan.split("\n") if line.strip()]

    rl = StudyPlannerRL(parsed_topics, days)
    study_plan = rl.generate_plan()
    return jsonify({"plan": study_plan})

if __name__ == "__main__":
    app.run(debug=True)