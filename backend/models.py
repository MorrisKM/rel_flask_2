from exts import db

class Patient(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  name = db.Column(db.String(30), nullable=False)
  phone = db.Column(db.String(12), nullable=False)
  age = db.Column(db.Integer, nullable=False)
  sex = db.Column(db.String, nullable=False)

  medical_record = db.relationship('Medical_Record', back_populates='patient')

  def __repr__(self):
    return f'<name: {self.name}>'

  def save(self):
    db.session.add(self)
    db.session.commit() 
  
  def delete(self):
    db.session.delete(self)
    db.session.commit()

  def update(self, name, phone, age, sex):
    self.name = name
    self.phone = phone
    self.age = age
    self.sex = sex

    db.session.commit()


class Doctor(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  name = db.Column(db.String(30), nullable=False)
  phone = db.Column(db.String(12), nullable=False)
  speciality = db.Column(db.String(40), nullable=False)

  def __repr__(self):
    return f'<name: {self.name}>'

  def save(self):
    db.session.add(self)
    db.session.commit() 
  
  def delete(self):
    db.session.delete(self)
    db.session.commit()

  def update(self, name, phone, speciality):
    self.name = name
    self.phone = phone
    self.speciality = speciality

    db.session.commit()

"""
medical_record:
  id = Integer
  patients_id = Integer , Foreign key
  allergies = String
  height = Integer
  weight = Integer
  patient = relationship
"""

class Medical_Record(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  patients_id = db.Column(db.Integer, db.ForeignKey('patient.id'))
  allergies = db.Column(db.String, nullable=False)
  height = db.Column(db.Integer, nullable=False)
  weight = db.Column(db.Integer, nullable=False)

  patient = db.relationship('Patient', back_populates='medical_record')

  def __repr__(self):
    return f'<medical record for: {self.patient.name}>'

  def save(self):
    db.session.add(self)
    db.session.commit() 
  
  def delete(self):
    db.session.delete(self)
    db.session.commit()

  


