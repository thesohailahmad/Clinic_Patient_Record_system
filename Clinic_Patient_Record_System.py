import json
class Clinic:
    def __init__(self, clinic_name):
        self.clinic_name = clinic_name
        self.__patients = []

    def add_patient(self, patient):
        self.__patients.append(patient)
        print(f"Patient added to {self.clinic_name} successfully!")

    def show_all_patients(self):
        if len(self.__patients) == 0:
            print("No patients registered yet.")
            return
        print(f"--- {self.clinic_name} — All Patients ")
        for p in self.__patients:
            p.display_info()
            p.bmi_index()
            print()

    def search_by_name(self, name):
        for p in self.__patients:
            if p.name.lower() == name.lower():
                return p
        return None

    def total_patients(self):
        print(f"Total patients: {len(self.__patients)}")
class Patient:
    def __init__(self,name,age,blood_pressure,weight_kg,height):
        self.name = name
        self.age = age
        self.blood_pressure = blood_pressure
        self.weight_kg = weight_kg
        self.height = height

    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self,value):
        if value == "":
            raise ValueError("Name cannot be empty")
        self.__name = value
    @property
    def age(self):
        return self.__age
    @age.setter
    def age(self,value):
        if value < 0 or value > 120 :
            raise ValueError("Age must be in between 0 to 120")
        self.__age = value
    @property
    def blood_pressure(self):
        return self.__blood_pressure
    @blood_pressure.setter
    def blood_pressure(self, value):
        parts = value.split("/")
        if len(parts) != 2 or not parts[0].isdigit() or not parts[1].isdigit():
            raise ValueError("Blood pressure must be in '120/80'")
        self.__blood_pressure = value
    @property
    def weight_kg(self):
        return self.__weight_kg
    @weight_kg.setter
    def weight_kg(self,value):
        if value <= 0:
            raise ValueError("Weight must be greater than zero")
        self.__weight_kg = value
    @property
    def height(self):
        return self.__height
    @height.setter
    def height(self,value):
        if value <= 0:
            raise ValueError("Height must be greater than zero...")
        self.__height = value
    def bmi_index(self):
        height_m =  self.__height/100
        bmi = self.__weight_kg / height_m** 2
        if bmi < 18:
            print("Under weight")
       
        elif bmi < 25:
            print("Normal Weight")
        elif bmi < 30:
            print("Over Weight")
        else:
            print("Obese")
    def display_info(self):
        print("---Detail---")
        print(f"Name of Patient is {self.__name}.")
        print(f"Age of patient is {self.__age}.")
        print(f"Blood Pressure of patient is {self.__blood_pressure}.")
        print(f"Weight of patient is {self.__weight_kg}.")
        print(f"Height of patient is {self.height}.")
clinic_name = input("Please enter clinic name..")
clinic = Clinic(clinic_name)

def save_to_json(self):
    data = []
    for p in self.__patients:
        data.append({
            "name": p.name,
            "age": p.age,
            "blood_pressure": p.blood_pressure,
            "weight_kg": p.weight_kg,
            "height": p.height
        })
    with open("patients.json", "w") as file:
        json.dump(data, file, indent=4)
    print("Records saved successfully!")

def load_from_json(self):
    try:
        with open("patients.json", "r") as file:
            data = json.load(file)
        for record in data:
            p = Patient(
                record["name"],
                record["age"],
                record["blood_pressure"],
                record["weight_kg"],
                record["height"]
            )
            self.__patients.append(p)
        print(f"{len(data)} patient records loaded successfully!")
    except FileNotFoundError:
        print("No saved records found.")
def add_patient_menu():
    print("---Add New Patient---")
    try:
        name = input("Please Enter patient name: ")
        age = int(input("Please Enter patient age: "))
        blood_pressure = input("Please Enter patient blood pressure (e.g. 120/80): ")
        weight_kg = float(input("Please Enter patient weight in kg: "))
        height = float(input("plesase Enter patient height in cm: "))

        p = Patient(name, age, blood_pressure, weight_kg, height)
        clinic.add_patient(p)

    except ValueError as e:
        print(f"Please enter valid input: {e}")

def search_patient_menu():
    name = input("\nEnter patient name to search: ")
    result = clinic.search_by_name(name)
    if result:
        print("\n--- Patient Found ---")
        result.display_info()
        result.bmi_index()
    else:
        print(f"No patient found with name '{name}'.")

while True:
    print(f"---{clinic.clinic_name} Menu---")
    print("1. Add Patient")
    print("2. View All Patients")
    print("3. Search Patient by Name")
    print("4. Total Patients")
    print("5. Save Record") 
    print("6. Load Record") 
    print("7. Exit") 
    choice = input("Enter your choice: ")

    if choice == "1":
        add_patient_menu()
    elif choice == "2":
        clinic.show_all_patients()
    elif choice == "3":
        search_patient_menu()
    elif choice == "4":
        clinic.total_patients()
    elif choice == "5":
        clinic.save_to_json()
    elif choice == "6":
        clinic.load_from_json()
    elif choice == "7":
        print("Stay blessed!")
        break
    else:
        print("Invalid choice!! Please enter 1-5.")