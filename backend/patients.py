from flask_restx import Resource, fields, Namespace
from flask import request
from models import Patient

patient_ns = Namespace('patient', description="a patient's namespace")

patient_model = patient_ns.model(
  'patient',
  {
    "id" : fields.Integer(),
    "name" : fields.String(),
    "phone" : fields.String(),
    "age" : fields.Integer(),
    "sex" : fields.String()
  }
)

@patient_ns.route('/patients')
class PatientsResource(Resource):
  @patient_ns.marshal_list_with(patient_model)
  def get(self):
    all_patients = Patient.query.all()
    return all_patients
  
  @patient_ns.marshal_with(patient_model)
  @patient_ns.expect(patient_ns)
  def post(self):
    data = request.get_json()
    new_patient = Patient(
      name = data.get('name'),
      phone = data.get('phone'),
      age = data.get('age'),
      sex = data.get('sex')
    )
    new_patient.save()

    return new_patient
  

@patient_ns.route('/patients/<int:id>')
class PatientResource(Resource):
  @patient_ns.marshal_with(patient_model)
  @patient_ns.expect(patient_model)
  def put(self, id):
    data = request.get_json()
    patient_to_update = Patient.query.get_or_404(id)
    patient_to_update.update(data.get('name'), data.get('phone'), data.get('age'), data.get('sex')
    )

    return patient_to_update
  
  @patient_ns.marshal_with(patient_model)
  def delete(self, id):
    patient_to_delete = Patient.query.get_or_404(id)
    patient_to_delete.delete()

    return patient_to_delete