from modules.patient import create_patient, display_patient
from modules.doctor import add_doctor, display_doctors
from modules.billing import calculate_bill
from modules.file_handler import save_patient, read_patients
from modules.utils import validate_age, validate_amount

try:
    print("===== Hospital Management System =====")

    # -------- Patient --------
    name = input("Enter patient name: ")
    age = int(input("Enter age: "))
    disease = input("Enter disease: ")

    validate_age(age)

    patient = create_patient(name, age, disease)
    display_patient(patient)

    save_patient(patient)

    # -------- Set Usage --------
    diseases = set()
    diseases.add(disease)
    diseases.add("Flu")
    diseases.add("Diabetes")

    print("\nUnique Diseases:", diseases)

    # -------- File Read --------
    read_patients()

    # -------- Doctors --------
    d1 = add_doctor("Dr. Ravi", "Cardiologist")
    d2 = add_doctor("Dr. Sita", "Neurologist")
    doctors = [d1, d2]

    display_doctors(doctors)

    # -------- Billing --------
    consultation = float(input("\nEnter consultation fee: "))
    medicine = float(input("Enter medicine cost: "))

    validate_amount(consultation)
    validate_amount(medicine)

    total = calculate_bill(consultation, medicine)
    print("Total Bill:", total)

except ValueError as ve:
    print("Value Error:", ve)

except Exception as e:
    print("Unexpected Error:", e)

finally:
    print("\nThank you for using the system")
