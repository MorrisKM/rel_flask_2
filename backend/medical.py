from flask_restx import Resource, fields, Namespace
from flask import request
from models import Medical_Record, Patient

medical_ns = Namespace('medical', description='a namespace for medical')

medical_model = medical_ns.model(
  'Medical',
  {
    "patient_id" : fields.Integer(),
    "allergies" : fields.String(),
    "height" : fields.Integer(),
    "weight" : fields.Integer()
  }
)

@medical_ns.route('/medicals')
class MedicalsResource(Resource):
  @medical_ns.marshal_list_with(medical_model)
  def get(self):
    medicals = Medical_Record.query.all()

    return medicals
  
  @medical_ns.marshal_with(medical_model)
  @medical_ns.expect(medical_model)
  def post(self):
    data = request.get_json()
    #filter the patient by id
    patientId = data.get('patient_id')
    patient = Patient.query.get_or_404(patientId)
    medical_record = Medical_Record(
      id = data.get('patient_id'),
      patients_id = data.get("patient_id"),
      allergies = data.get('allergies'),
      height = data.get('height'),
      weight = data.get('weight'),
      patient = patient
    )
    medical_record.save()

    return medical_record
  

@medical_ns.route('/medicals/<int:id>')
class MedicalResource(Resource):
  @medical_ns.marshal_with(medical_model)
  def delete(self, id):
    medical_to_delete = Medical_Record.query.get_or_404(id)
    medical_to_delete.delete()

    # return {"message": f"medical for {medical_to_delete.patient.name} successfully deleted"}
       
    return medical_to_delete