class Doctor:
    def __init__(self, firstname, lastname, age, specialization):
        self.__firstname = firstname
        self.__lastname = lastname
        self.__age = age
        self.__specialization = specialization
        self.__patients = []

    def add_patient(self, patient):
        if patient not in self.__patients:
            self.__patients.append(patient)
            return True
        return False

    def get_all_patients(self):
        return self.__patients

    def remove_patient(self, patient):
        if patient in self.__patients:
            self.__patients.remove(patient)
            return True
        return False

    def __repr__(self):
        return (f"\nИмя доктора: {self.__firstname} "
                f"\nФамилия: {self.__lastname}"
                f"\nСпециализация: {self.__specialization}\n")