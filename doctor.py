def add_doctor(name, specialization):
    return {
        "name": name,
        "specialization": specialization
    }

def display_doctors(doctors):
    print("\nDoctor List:")
    for doc in doctors:
        print(f"{doc['name']} - {doc['specialization']}")
