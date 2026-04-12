def save_patient(patient):
    with open("patients.txt", "a") as f:
        f.write(f"{patient['name']},{patient['age']},{patient['disease']}\n")

def read_patients():
    try:
        print("\nStored Patient Records:")
        with open("patients.txt", "r") as f:
            for line in f:
                name, age, disease = line.strip().split(",")
                print(f"Name: {name}, Age: {age}, Disease: {disease}")
    except FileNotFoundError:
        print("No records found.")
