from . import db

#Camper model
class Camper(db.Model):
    __tablename__ = 'campers'

    id = db.Column(db.Integer, primary_key=True)
    _name = db.Column('name', db.String, nullable=False)
    _age = db.Column('age', db.Integer, nullable=False)

    signups = db.relationship('Signup', back_populates='camper', cascade='all, delete-orphan')

    #Property for name validation
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Name is required.")
        self._name = value

    #Property for age validation
    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if type(value) != int or value < 8 or value > 18:
            raise ValueError("Age must be an integer between 8 and 18.")
        self._age = value

    def __repr__(self):
        return f"<Camper {self.name}, age {self.age}>"


#Activity model
class Activity(db.Model):
    __tablename__ = 'activities'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    difficulty = db.Column(db.Integer, nullable=False)

    signups = db.relationship('Signup', back_populates='activity', cascade='all, delete-orphan')

    def __repr__(self):
        return f"<Activity {self.name}, difficulty {self.difficulty}>"


#Signup model
class Signup(db.Model):
    __tablename__ = 'signups'

    id = db.Column(db.Integer, primary_key=True)
    _time = db.Column('time', db.Integer, nullable=False)
    camper_id = db.Column(db.Integer, db.ForeignKey('campers.id'), nullable=False)
    activity_id = db.Column(db.Integer, db.ForeignKey('activities.id'), nullable=False)

    camper = db.relationship('Camper', back_populates='signups')
    activity = db.relationship('Activity', back_populates='signups')

    #Property for time validation
    @property
    def time(self):
        return self._time

    @time.setter
    def time(self, value):
        if type(value) != int or value < 0 or value > 23:
            raise ValueError("Time must be an integer between 0 and 23.")
        self._time = value

    def __repr__(self):
        return f"<Signup camper_id={self.camper_id}, activity_id={self.activity_id}, time={self.time}>"
