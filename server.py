from flask import Flask, request, jsonify, render_template
from tree_builder import build_course_tree, get_all_courses, find_course_by_name
from course import Course

def CalcAvailableHours(GPA):
    if GPA >= 3.0:
        return 21
    elif GPA >= 2.0:
        return 18
    else:
        return 13

def recommend_courses(root, completed, GPA):
    available_hours = CalcAvailableHours(GPA)
    available = root.get_next_courses(completed)

    weighted = []
    for course_name in available:
        c = find_course_by_name(root, course_name)
        if c:
            weighted.append({
                "name": c.course_name,
                "weight": c.calculate_weight(),
                "hours": c.hours
            })

    weighted.sort(key=lambda x: x["weight"], reverse=True)

    selected = []
    total_hours = 0
    for c in weighted:
        if total_hours + c["hours"] <= available_hours:
            selected.append(c)
            total_hours += c["hours"]

    return {
        "gpa": GPA,
        "max_hours": available_hours,
        "total_enrolled_hours": total_hours,
        "recommended_courses": selected,
        "available_courses": weighted
    }

app = Flask(__name__)

# === Build the tree once when the app starts ===
root = build_course_tree()


@app.route("/")
def index():
    # Get all courses to show in the select box
    courses = get_all_courses(root)
    return render_template("index.html", courses=courses)


@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json()
    gpa = data.get("gpa")
    completed = data.get("completed", [])
    result = recommend_courses(root, completed, float(gpa))
    return jsonify(result)


# # === Root endpoint (optional for testing) ===
# @app.route("/", methods=["GET"])
# def home():
#     return jsonify({
#         "message": "Welcome to the Course Recommendation API",
#         "endpoints": {
#             "GET /courses": "List all available courses",
#             "POST /recommend": "Get recommended courses based on GPA and completed ones"
#         }
#     })


if __name__ == "__main__":
    app.run(debug=True)
