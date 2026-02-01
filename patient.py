class Patient:
    def __init__(self, firstname, lastname, age, gender):
        self.__firstname = firstname
        self.__lastname = lastname
        self.__age = age
        self.__gender = gender

    def __repr__(self):
        return (f'\nИмя пациента: {self.__firstname} '
                f'\nФамилия: {self.__lastname}\n')