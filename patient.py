def create_patient(name, age, disease):
    return {
        "name": name,
        "age": age,
        "disease": disease
    }

def display_patient(patient):
    print("\nPatient Details:")
    for key, value in patient.items():
        print(f"{key.capitalize()}: {value}")
