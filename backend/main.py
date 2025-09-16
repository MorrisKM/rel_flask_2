from flask import Flask
from exts import db
from flask_restx import Api, Resource, fields
from config import DevCofig
from flask_migrate import Migrate
from models import Patient
from patients import patient_ns
from doctors import doctor_ns
from medical import medical_ns

app=Flask(__name__)
app.config.from_object(DevCofig)
db.init_app(app)

api = Api(app, doc='/docs')
migrate = Migrate(app, db)
api.add_namespace(patient_ns)
api.add_namespace(doctor_ns)
api.add_namespace(medical_ns)


if __name__ == "__main__":
  app.run(port=5002)