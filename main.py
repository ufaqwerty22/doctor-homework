from doctor import Doctor
from patient import Patient
from queue import Queue


doc = Doctor('Иван', 'Кузнецов', '34', 'Терапевт')
pat1 = Patient('Елена', 'Смирнова', '21', 'Ж')
pat2 = Patient('Сергей', 'Мирный', '56', 'М')
q = Queue(doc)

q.set_doctor(doc)
q.add_patient_in_queue(pat2)
q.add_patient_in_queue(pat1)
print(q.get_queue(), q.add_served_patient(pat2))
print(q.get_doctor(), q.get_served_patients(), q.get_queue())
print(q.clear_queue(), q.clear_served_patients(), q.get_queue(), q.get_served_patients())
q.add_patient_in_queue(pat1)
print(q.get_queue())
q.add_served_patient(pat1)
print(q.get_queue())