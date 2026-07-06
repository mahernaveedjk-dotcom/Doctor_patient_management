patients = []
doctors = []
appointments = []

class Patient:
    def __init__(self,name,patient_id,age,disease):
        self.name = name
        self.patient_id = patient_id
        self.age = age
        self.disease = disease

    def show_details(self):
        print(f"Patient name is '{self.name}'\nPatient ID is {self.patient_id}\n His/her age is {self.age}\nHe/Her is suffering from {self.disease}")

    def update_disease(self,new_disease):
        # new_disease = input("Enter new disease: ")
        self.disease = new_disease

class Doctor:
    def __init__(self,name,doctor_id,specialization):
        self.name = name
        self.doctor_id = doctor_id
        self.specialization = specialization

    def show_details(self):
        print(f"Doctor name is {self.name}\nHis/her ID is {self.doctor_id}\nHis/Her Specialization is {self.specialization}")


class Appointment:
    def __init__(self,patient,doctor,date):
        self.patient = patient
        self.doctor = doctor
        self.date = date

    def show_appointment(self):
        print("=======YOUR APPOINTMENT DATE AND DOCTOR INFO IS=======")
        print(f"Patient name is {self.patient}\nHis doctor is {self.doctor}\nAppointment date is {self.date}")


def show_all_patient():
    for x in patients:
        x.show_details()

def show_all_doctors():
    for y in doctors:
        y.show_details()

def show_appointment():
    for z in appointments:
        z.show_appointment()

def book_appointment():
    patient_name = input("Enter patient name: ")
    doctor_name = input("Enter doctor name: ")
    date = input("Enter appointment date: ")
    obj = Appointment(patient_name, doctor_name, date)
    appointments.append(obj)

def add_patient():
    name = input("Enter patient name: ")
    patient_id = int(input("Enter patient ID: "))
    age = int(input("Enter patient AGE: "))
    disease = input("Enter patient disease: ")
    obj = Patient(name,patient_id,age,disease)
    patients.append(obj)

def add_doctor():
    name = input("Enter doctor name: ")
    doctor_id = int(input("Enter doctor ID: "))
    specialization = input("Enter doctor's specialization: ")
    obj = Doctor(name,doctor_id,specialization)
    doctors.append(obj)

def search_patient():
    search_patient = int(input("Enter patient ID: "))
    for x in patients:

        if x.patient_id == search_patient:
            x.show_details()
            return

    print("NOT FOUND....")

while True:
    print("\npress 1 Add Patient")
    print("press 2 Add Doctor")
    print("press 3 Book Appointment")
    print("press 4 Show All Patients")
    print("press 5 Show All Doctors")
    print("press 6 Show Appointments")
    print("press 7 Search Patient by ID")
    print("press 8 Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_patient()
    elif choice == "2":       
        add_doctor()
    elif choice == "3":
        book_appointment()    
    elif choice == "4":
        search_patient()
    elif choice == "5":
        show_all_doctors()    
    elif choice == "6":
        show_appointment() 
    elif choice == "7":
        search_patient()
    elif choice == "8":
        print("Goodbye!")
        break                
    else:
        print("INVALID CHOICE.....,.")