class Doctor:
    def __init__(self, name_d, speciality ):
        self.name_d = name_d
        self.speciality = speciality

class Patient:
    def init(self, name_p, age):
        self.name_p = name_p
        self.age = age

class Appointment (Doctor, Patient):
    def init(self,date, name_d, speciality, name_p , age):
        self.date = date
        super().init(name_d, speciality)
        super().init( name_p , age)

    def show_appointment(self):
        return (f"Sana: {self.date} "
                f" Bemor: {self.name_p}, {self.age}: yosh  "
                f" Shifokor: {self.name_d}, {self.speciality} ")

