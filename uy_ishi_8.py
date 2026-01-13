class Doctor:
    def __init__(self, name_d, speciality ):
        self.name_d = name_d
        self.speciality = speciality

class Patient:
    def __init__(self, name_p, age):
        self.name_p = name_p
        self.age = age

class Appointment (Doctor, Patient):
    def __init__(self,date, name_d, speciality, name_p , age):
        self.date = date
        Doctor.__init__(self, name_d, speciality)
        Patient.__init__(self , name_p , age)

    def show_appointment(self):
        return (f"Sana: {self.date} \n"
                f" Bemor: {self.name_p}, {self.age}: yosh  \n"
                f" Shifokor: {self.name_d}, {self.speciality} ")

doctor1 = Doctor("Asadbek", "hirurg")
doctor2 = Doctor("Shahnoza", "stamatolog")

patient1 = Patient("tohirjon", 25)
patient2 = Patient("ahadbek", 50)

apointment1 = Appointment(
    "25.12.2025",
    doctor1.name_d,
    doctor1.speciality,
    patient2.name_p,
    patient2.age
)

apointment2 = Appointment(
    "01.13.2026",
    doctor2.name_d,
    doctor2.speciality,
    patient1.name_p,
    patient1.age
)

print(apointment1.show_appointment())
print(apointment2.show_appointment())