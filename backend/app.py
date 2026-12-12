import os
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

API_NINJAS_KEY = os.environ.get("API_NINJAS_KEY", "")

FALLBACK_WORKOUTS = {
    "chest": [
        {"name": "Dumbbell Bench Press", "muscle": "chest", "difficulty": "intermediate"},
        {"name": "Pushups", "muscle": "chest", "difficulty": "beginner"},
        {"name": "Incline Dumbbell Flyes", "muscle": "chest", "difficulty": "intermediate"},
        {"name": "Barbell Bench Press", "muscle": "chest", "difficulty": "intermediate"},
        {"name": "Incline Barbell Bench Press", "muscle": "chest", "difficulty": "intermediate"},
        {"name": "Decline Barbell Bench Press", "muscle": "chest", "difficulty": "intermediate"},
        {"name": "Decline Dumbbell Bench Press", "muscle": "chest", "difficulty": "intermediate"},
        {"name": "Cable Crossover", "muscle": "chest", "difficulty": "intermediate"},
        {"name": "Pec Deck Machine Fly", "muscle": "chest", "difficulty": "beginner"},
        {"name": "Chest Dips", "muscle": "chest", "difficulty": "intermediate"},
        {"name": "Decline Pushups", "muscle": "chest", "difficulty": "intermediate"},
        {"name": "Incline Pushups", "muscle": "chest", "difficulty": "beginner"},
        {"name": "Flat Dumbbell Flyes", "muscle": "chest", "difficulty": "beginner"},
        {"name": "Machine Chest Press", "muscle": "chest", "difficulty": "beginner"},
        {"name": "Floor Dumbbell Press", "muscle": "chest", "difficulty": "intermediate"},
    ],
    "biceps": [
        {"name": "Incline Hammer Curls", "muscle": "biceps", "difficulty": "beginner"},
        {"name": "Wide-Grip Barbell Curl", "muscle": "biceps", "difficulty": "beginner"},
        {"name": "EZ-Bar Spider Curl", "muscle": "biceps", "difficulty": "intermediate"},
        {"name": "Standing Barbell Curl", "muscle": "biceps", "difficulty": "beginner"},
        {"name": "Alternating Dumbbell Curl", "muscle": "biceps", "difficulty": "beginner"},
        {"name": "Concentration Curl", "muscle": "biceps", "difficulty": "beginner"},
        {"name": "Preacher Curl", "muscle": "biceps", "difficulty": "intermediate"},
        {"name": "Cable Bicep Curl", "muscle": "biceps", "difficulty": "beginner"},
        {"name": "Cross-Body Hammer Curl", "muscle": "biceps", "difficulty": "beginner"},
        {"name": "Zottman Curl", "muscle": "biceps", "difficulty": "intermediate"},
        {"name": "EZ-Bar Curl", "muscle": "biceps", "difficulty": "beginner"},
        {"name": "Incline Dumbbell Curl", "muscle": "biceps", "difficulty": "intermediate"},
        {"name": "High Cable Curl", "muscle": "biceps", "difficulty": "intermediate"},
        {"name": "Reverse Barbell Curl", "muscle": "biceps", "difficulty": "intermediate"},
        {"name": "Seated Dumbbell Curl", "muscle": "biceps", "difficulty": "beginner"},
    ],
    "triceps": [
        {"name": "Triceps Pushdown", "muscle": "triceps", "difficulty": "beginner"},
        {"name": "Overhead Dumbbell Extension", "muscle": "triceps", "difficulty": "intermediate"},
        {"name": "Close-Grip Bench Press", "muscle": "triceps", "difficulty": "intermediate"},
        {"name": "Skull Crushers (EZ-Bar)", "muscle": "triceps", "difficulty": "intermediate"},
        {"name": "Rope Triceps Pushdown", "muscle": "triceps", "difficulty": "beginner"},
        {"name": "Triceps Dips", "muscle": "triceps", "difficulty": "intermediate"},
        {"name": "Overhead Cable Extension", "muscle": "triceps", "difficulty": "beginner"},
        {"name": "Dumbbell Kickbacks", "muscle": "triceps", "difficulty": "beginner"},
        {"name": "Close-Grip Pushups", "muscle": "triceps", "difficulty": "beginner"},
        {"name": "Single-Arm Cable Pushdown", "muscle": "triceps", "difficulty": "beginner"},
        {"name": "Lying Dumbbell Triceps Extension", "muscle": "triceps", "difficulty": "intermediate"},
        {"name": "Bench Dips", "muscle": "triceps", "difficulty": "beginner"},
        {"name": "V-Bar Triceps Pushdown", "muscle": "triceps", "difficulty": "beginner"},
        {"name": "Seated Overhead EZ-Bar Extension", "muscle": "triceps", "difficulty": "intermediate"},
        {"name": "Diamond Pushups", "muscle": "triceps", "difficulty": "intermediate"},
    ],
    "lats": [
        {"name": "Lat Pulldown", "muscle": "lats", "difficulty": "beginner"},
        {"name": "Bent-Over Barbell Row", "muscle": "lats", "difficulty": "intermediate"},
        {"name": "Single-Arm Dumbbell Row", "muscle": "lats", "difficulty": "beginner"},
        {"name": "Pull-Ups", "muscle": "lats", "difficulty": "intermediate"},
        {"name": "Seated Cable Row", "muscle": "lats", "difficulty": "beginner"},
        {"name": "Straight-Arm Lat Pulldown", "muscle": "lats", "difficulty": "beginner"},
        {"name": "T-Bar Row", "muscle": "lats", "difficulty": "intermediate"},
        {"name": "Chin-Ups", "muscle": "lats", "difficulty": "intermediate"},
        {"name": "Chest-Supported Dumbbell Row", "muscle": "lats", "difficulty": "beginner"},
        {"name": "Close-Grip Lat Pulldown", "muscle": "lats", "difficulty": "beginner"},
        {"name": "Pendlay Row", "muscle": "lats", "difficulty": "intermediate"},
        {"name": "Machine Row", "muscle": "lats", "difficulty": "beginner"},
        {"name": "Dumbbell Pullover", "muscle": "lats", "difficulty": "intermediate"},
        {"name": "Inverted Row", "muscle": "lats", "difficulty": "beginner"},
        {"name": "One-Arm Cable Row", "muscle": "lats", "difficulty": "intermediate"},
    ],
    "abdominals": [
        {"name": "Plank", "muscle": "abdominals", "difficulty": "beginner"},
        {"name": "Hanging Leg Raise", "muscle": "abdominals", "difficulty": "intermediate"},
        {"name": "Cable Crunch", "muscle": "abdominals", "difficulty": "beginner"},
        {"name": "Bicycle Crunches", "muscle": "abdominals", "difficulty": "beginner"},
        {"name": "Russian Twists", "muscle": "abdominals", "difficulty": "beginner"},
        {"name": "Ab Rollout", "muscle": "abdominals", "difficulty": "intermediate"},
        {"name": "Mountain Climbers", "muscle": "abdominals", "difficulty": "beginner"},
        {"name": "Dead Bug", "muscle": "abdominals", "difficulty": "beginner"},
        {"name": "Side Plank", "muscle": "abdominals", "difficulty": "beginner"},
        {"name": "Reverse Crunch", "muscle": "abdominals", "difficulty": "beginner"},
        {"name": "Captain's Chair Knee Raise", "muscle": "abdominals", "difficulty": "intermediate"},
        {"name": "Flutter Kicks", "muscle": "abdominals", "difficulty": "beginner"},
        {"name": "Hollow Body Hold", "muscle": "abdominals", "difficulty": "intermediate"},
        {"name": "Woodchoppers", "muscle": "abdominals", "difficulty": "intermediate"},
        {"name": "Toe Touches", "muscle": "abdominals", "difficulty": "beginner"},
    ],
    "quadriceps": [
        {"name": "Barbell Back Squat", "muscle": "quadriceps", "difficulty": "intermediate"},
        {"name": "Leg Press", "muscle": "quadriceps", "difficulty": "beginner"},
        {"name": "Bulgarian Split Squat", "muscle": "quadriceps", "difficulty": "intermediate"},
        {"name": "Leg Extension Machine", "muscle": "quadriceps", "difficulty": "beginner"},
        {"name": "Goblet Squat", "muscle": "quadriceps", "difficulty": "beginner"},
        {"name": "Front Squat", "muscle": "quadriceps", "difficulty": "intermediate"},
        {"name": "Walking Lunges", "muscle": "quadriceps", "difficulty": "beginner"},
        {"name": "Hack Squat", "muscle": "quadriceps", "difficulty": "intermediate"},
        {"name": "Step-Ups", "muscle": "quadriceps", "difficulty": "beginner"},
        {"name": "Reverse Lunges", "muscle": "quadriceps", "difficulty": "beginner"},
        {"name": "Sissy Squat", "muscle": "quadriceps", "difficulty": "intermediate"},
        {"name": "Wall Sit", "muscle": "quadriceps", "difficulty": "beginner"},
        {"name": "Dumbbell Squat", "muscle": "quadriceps", "difficulty": "beginner"},
        {"name": "Smith Machine Squat", "muscle": "quadriceps", "difficulty": "beginner"},
        {"name": "Jump Squats", "muscle": "quadriceps", "difficulty": "intermediate"},
    ],
    "hamstrings": [
        {"name": "Romanian Deadlift", "muscle": "hamstrings", "difficulty": "intermediate"},
        {"name": "Lying Leg Curl", "muscle": "hamstrings", "difficulty": "beginner"},
        {"name": "Glute-Ham Raise", "muscle": "hamstrings", "difficulty": "intermediate"},
        {"name": "Seated Leg Curl", "muscle": "hamstrings", "difficulty": "beginner"},
        {"name": "Dumbbell Romanian Deadlift", "muscle": "hamstrings", "difficulty": "beginner"},
        {"name": "Single-Leg Romanian Deadlift", "muscle": "hamstrings", "difficulty": "intermediate"},
        {"name": "Nordic Hamstring Curl", "muscle": "hamstrings", "difficulty": "intermediate"},
        {"name": "Good Mornings", "muscle": "hamstrings", "difficulty": "intermediate"},
        {"name": "Swiss Ball Leg Curl", "muscle": "hamstrings", "difficulty": "beginner"},
        {"name": "Stiff-Leg Deadlift", "muscle": "hamstrings", "difficulty": "intermediate"},
        {"name": "Standing Single-Leg Curl", "muscle": "hamstrings", "difficulty": "beginner"},
        {"name": "Kettlebell Swing", "muscle": "hamstrings", "difficulty": "intermediate"},
        {"name": "Cable Pull-Through", "muscle": "hamstrings", "difficulty": "beginner"},
        {"name": "Slider Hamstring Curl", "muscle": "hamstrings", "difficulty": "intermediate"},
        {"name": "Barbell Deadlift", "muscle": "hamstrings", "difficulty": "intermediate"},
    ],
    "shoulders": [
        {"name": "Overhead Barbell Press", "muscle": "shoulders", "difficulty": "intermediate"},
        {"name": "Dumbbell Lateral Raise", "muscle": "shoulders", "difficulty": "beginner"},
        {"name": "Seated Dumbbell Shoulder Press", "muscle": "shoulders", "difficulty": "beginner"},
        {"name": "Arnold Press", "muscle": "shoulders", "difficulty": "intermediate"},
        {"name": "Cable Lateral Raise", "muscle": "shoulders", "difficulty": "beginner"},
        {"name": "Front Dumbbell Raise", "muscle": "shoulders", "difficulty": "beginner"},
        {"name": "Face Pulls", "muscle": "shoulders", "difficulty": "beginner"},
        {"name": "Reverse Pec Deck Fly", "muscle": "shoulders", "difficulty": "beginner"},
        {"name": "Bent-Over Rear Delt Fly", "muscle": "shoulders", "difficulty": "beginner"},
        {"name": "Upright Barbell Row", "muscle": "shoulders", "difficulty": "intermediate"},
        {"name": "Machine Shoulder Press", "muscle": "shoulders", "difficulty": "beginner"},
        {"name": "Landmine Press", "muscle": "shoulders", "difficulty": "intermediate"},
        {"name": "Pike Pushups", "muscle": "shoulders", "difficulty": "intermediate"},
        {"name": "Dumbbell Shrugs", "muscle": "shoulders", "difficulty": "beginner"},
        {"name": "Cable Front Raise", "muscle": "shoulders", "difficulty": "beginner"},
    ],
    "forearms": [
        {"name": "Barbell Wrist Curl", "muscle": "forearms", "difficulty": "beginner"},
        {"name": "Reverse Barbell Curl", "muscle": "forearms", "difficulty": "intermediate"},
        {"name": "Dumbbell Wrist Extension", "muscle": "forearms", "difficulty": "beginner"},
        {"name": "Farmer's Walk", "muscle": "forearms", "difficulty": "beginner"},
        {"name": "Behind-the-Back Barbell Wrist Curl", "muscle": "forearms", "difficulty": "intermediate"},
        {"name": "Hammer Curl", "muscle": "forearms", "difficulty": "beginner"},
        {"name": "Reverse Cable Curl", "muscle": "forearms", "difficulty": "beginner"},
        {"name": "Plate Pinch Hold", "muscle": "forearms", "difficulty": "beginner"},
        {"name": "Towel Pull-Up Hang", "muscle": "forearms", "difficulty": "intermediate"},
        {"name": "Dumbbell Pronation & Supination", "muscle": "forearms", "difficulty": "beginner"},
        {"name": "Wrist Roller", "muscle": "forearms", "difficulty": "intermediate"},
        {"name": "Zottman Curl", "muscle": "forearms", "difficulty": "intermediate"},
        {"name": "Dead Hang", "muscle": "forearms", "difficulty": "beginner"},
        {"name": "Cable Wrist Curl", "muscle": "forearms", "difficulty": "beginner"},
        {"name": "Reverse EZ-Bar Curl", "muscle": "forearms", "difficulty": "beginner"},
    ],
}
selected_workouts = []


@app.route("/api/workouts", methods=["GET"])
def get_workouts():
    muscle = (request.args.get("muscle") or "chest").strip().lower()

    if API_NINJAS_KEY:
        try:
            resp = requests.get(
                "https://api.api-ninjas.com/v1/exercises",
                params={"muscle": muscle},
                headers={"X-Api-Key": API_NINJAS_KEY},
                timeout=8,
            )
            if resp.status_code == 200:
                return jsonify(resp.json()), 200
        except requests.RequestException:
            pass

    return jsonify(FALLBACK_WORKOUTS.get(muscle, FALLBACK_WORKOUTS["chest"])), 200


@app.route("/api/selected", methods=["GET", "POST", "DELETE"])
def manage_selected():
    global selected_workouts

    if request.method == "GET":
        return jsonify(selected_workouts), 200

    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        name = (data.get("name") or "").strip()
        muscle = (data.get("muscle") or "general").strip()

        if not name:
            return jsonify({"error": "Workout 'name' is required"}), 400

        exists = any(
            item.get("name", "").lower() == name.lower()
            and item.get("muscle", "").lower() == muscle.lower()
            for item in selected_workouts
        )
        if exists:
            return jsonify({"message": "Workout already in plan", "selected": selected_workouts}), 200

        new_item = {"name": name, "muscle": muscle}
        selected_workouts.append(new_item)
        return jsonify({"message": "Workout added", "item": new_item, "selected": selected_workouts}), 201

    if request.method == "DELETE":
        data = request.get_json(silent=True) or {}
        name = (data.get("name") or request.args.get("name") or "").strip()
        muscle = (data.get("muscle") or request.args.get("muscle") or "").strip()

        if not name:
            return jsonify({"error": "Provide 'name' to remove a workout"}), 400

        before_count = len(selected_workouts)
        selected_workouts = [
            item for item in selected_workouts
            if not (
                item.get("name", "").lower() == name.lower()
                and (not muscle or item.get("muscle", "").lower() == muscle.lower())
            )
        ]

        if len(selected_workouts) == before_count:
            return jsonify({"error": "Workout not found in plan"}), 404

        return jsonify({"message": "Workout removed", "removed": name, "selected": selected_workouts}), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)