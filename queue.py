class Queue:
    def __init__(self, doctor):
        self.__queue = []
        self.__doctor = doctor
        self.__served_patients = []

    def set_doctor(self, doctor):
        self.__doctor = doctor
        return self.__doctor

    def get_doctor(self):
        return self.__doctor

    def add_patient_in_queue(self, patient):
        if patient not in self.__queue:
            self.__queue.append(patient)
            return True
        return False

    def delete_patient_from_queue(self, patient):
        if patient in self.__queue:
            self.__queue.remove(patient)
            return True
        return False

    def clear_queue(self):
        if len(self.__queue) != 0:
            self.__queue.clear()
            return True
        return False

    def get_queue(self):
        return self.__queue

    def add_served_patient(self, served_patient):
        if self.__queue.index(served_patient) == 0:
            self.__served_patients.append(served_patient)
            self.__queue.remove(served_patient)
            return True
        return False

    def clear_served_patients(self):
        if len(self.__served_patients) != 0:
            self.__served_patients.clear()
            return True
        return False

    def get_served_patients(self):
        return self.__served_patients