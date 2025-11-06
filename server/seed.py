from server import create_app, db
from server.models import Camper, Activity, Signup

app = create_app()

# Use app context to work with the database
with app.app_context():

    # Clear existing data (optional)
    Signup.query.delete()
    Camper.query.delete()
    Activity.query.delete()

    # ---------- Create some campers ----------
    camper1 = Camper(name="Alice", age=10)
    camper2 = Camper(name="Bob", age=12)
    camper3 = Camper(name="Charlie", age=15)

    db.session.add_all([camper1, camper2, camper3])
    db.session.commit()

    # ---------- Create some activities ----------
    activity1 = Activity(name="Archery", difficulty=2)
    activity2 = Activity(name="Swimming", difficulty=3)
    activity3 = Activity(name="Hiking", difficulty=1)

    db.session.add_all([activity1, activity2, activity3])
    db.session.commit()

    # ---------- Create some signups ----------
    signup1 = Signup(time=9, camper_id=camper1.id, activity_id=activity1.id)
    signup2 = Signup(time=14, camper_id=camper2.id, activity_id=activity2.id)
    signup3 = Signup(time=11, camper_id=camper3.id, activity_id=activity3.id)

    db.session.add_all([signup1, signup2, signup3])
    db.session.commit()

    print("✅ Database seeded successfully!")
