from flask import Flask, jsonify, request
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from .models import db, Camper, Activity, Signup
from . import create_app

app = create_app()
# ROUTES
@app.route('/')
def home():
    return jsonify({"message": "Welcome to the Camping Fun API!"}), 200


#GET all campers
@app.route('/campers', methods=['GET'])
def get_campers():
    campers = Camper.query.all()
    return jsonify([
        {"id": c.id, "name": c.name, "age": c.age} for c in campers
    ]), 200


#ET one camper by ID (with signups)
@app.route('/campers/<int:id>', methods=['GET'])
def get_camper(id):
    camper = Camper.query.get(id)
    if not camper:
        return jsonify({"error": "Camper not found"}), 404

    return jsonify({
        "id": camper.id,
        "name": camper.name,
        "age": camper.age,
        "signups": [
            {
                "id": s.id,
                "time": s.time,
                "activity_id": s.activity_id,
                "activity": {
                    "id": s.activity.id,
                    "name": s.activity.name,
                    "difficulty": s.activity.difficulty
                }
            } for s in camper.signups
        ]
    }), 200


#POST create camper
@app.route('/campers', methods=['POST'])
def create_camper():
    data = request.get_json()

    try:
        new_camper = Camper(name=data.get('name'), age=data.get('age'))
        db.session.add(new_camper)
        db.session.commit()

        return jsonify({
            "id": new_camper.id,
            "name": new_camper.name,
            "age": new_camper.age
        }), 201
    except Exception as e:
        return jsonify({"errors": ["validation errors"]}), 400


#PATCH update camper
@app.route('/campers/<int:id>', methods=['PATCH'])
def update_camper(id):
    camper = Camper.query.get(id)
    if not camper:
        return jsonify({"error": "Camper not found"}), 404

    data = request.get_json()

    try:
        if "name" in data:
            camper.name = data["name"]
        if "age" in data:
            camper.age = data["age"]

        db.session.commit()

        return jsonify({
            "id": camper.id,
            "name": camper.name,
            "age": camper.age
        }), 202
    except Exception:
        return jsonify({"errors": ["validation errors"]}), 400


#GET all activities
@app.route('/activities', methods=['GET'])
def get_activities():
    activities = Activity.query.all()
    return jsonify([
        {"id": a.id, "name": a.name, "difficulty": a.difficulty} for a in activities
    ]), 200


#DELETE activity and cascade signups
@app.route('/activities/<int:id>', methods=['DELETE'])
def delete_activity(id):
    activity = Activity.query.get(id)
    if not activity:
        return jsonify({"error": "Activity not found"}), 404

    db.session.delete(activity)
    db.session.commit()
    return '', 204


#POST create signup
@app.route('/signups', methods=['POST'])
def create_signup():
    data = request.get_json()

    try:
        new_signup = Signup(
            time=data.get('time'),
            camper_id=data.get('camper_id'),
            activity_id=data.get('activity_id')
        )
        db.session.add(new_signup)
        db.session.commit()

        return jsonify({
            "id": new_signup.id,
            "time": new_signup.time,
            "camper_id": new_signup.camper_id,
            "activity_id": new_signup.activity_id,
            "activity": {
                "id": new_signup.activity.id,
                "name": new_signup.activity.name,
                "difficulty": new_signup.activity.difficulty
            },
            "camper": {
                "id": new_signup.camper.id,
                "name": new_signup.camper.name,
                "age": new_signup.camper.age
            }
        }), 201
    except Exception:
        return jsonify({"errors": ["validation errors"]}), 400


if __name__ == '__main__':
    app.run(port=5555, debug=True)
