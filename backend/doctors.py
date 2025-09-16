from flask_restx import Resource, fields, Namespace
from flask import request
from models import Doctor

doctor_ns = Namespace('doctor', description="A doctor's namespace")

doctor_model = doctor_ns.model(
  'doctor',
  {
    "name" : fields.String(),
    "phone" : fields.String(),
    "speciality" : fields.String()
  }
)

@doctor_ns.route('/doctors')
class DoctorsResource(Resource):
  @doctor_ns.marshal_list_with(doctor_model)
  def get(self):
    doctors = Doctor.query.all()

    return doctors
  
  @doctor_ns.marshal_with(doctor_model)
  @doctor_ns.expect(doctor_ns)
  def post(self):
    data = request.get_json()

    new_doctor = Doctor(
      name = data.get('name'),
      phone = data.get('phone'),
      speciality = data.get('speciality')
    )

    new_doctor.save()

    return new_doctor 


@doctor_ns.route('/doctors/<int:id>')
class DoctorResource(Resource):
  @doctor_ns.marshal_with(doctor_model)
  def put(self, id):
    data = request.get_json()
    doctor_to_update = Doctor.query.get_or_404(id)
    doctor_to_update.update(data.get("name"), data.get("phone"), data.get("speciality"))

    return doctor_to_update
  
  @doctor_ns.marshal_with(doctor_model)
  def delete(self, id):
    doctor_to_delete = Doctor.query.get_or_404(id)
    doctor_to_delete.delete()

    return doctor_to_delete

