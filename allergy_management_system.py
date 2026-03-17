# Initial State: Patients with allergies
patients = [
    {"Name": "Ali", "Allergies": ["Penicillin"], "Current_Drugs": []},
    {"Name": "Sara", "Allergies": [], "Current_Drugs": []},
    {"Name": "Mona", "Allergies": ["Aspirin"], "Current_Drugs": []}
]

# Safety Rule Function
def is_safe_allergy(patient, drug):
    """Check if giving drug to patient is safe regarding allergies"""
    if drug in patient["Allergies"]:
        return False, f"Unsafe! {patient['Name']} is allergic to {drug}"
    return True, f"{drug} is safe for {patient['Name']} ✅"

# Function to give drug
def give_drug(patient_name, drug):
    # Find patient
    patient = next((p for p in patients if p["Name"] == patient_name), None)
    if not patient:
        print(f"Patient {patient_name} not found!")
        return
    
    safe, message = is_safe_allergy(patient, drug)
    if safe:
        patient["Current_Drugs"].append(drug)
        print(f"{patient_name} given {drug}. {message}")
    else:
        print(f"Error! {message}")

# Example Usage
give_drug("Ali", "Penicillin")  # Should trigger allergy alert
give_drug("Sara", "Penicillin") # Safe
give_drug("Mona", "Aspirin")    # Should trigger allergy alert
give_drug("Mona", "Paracetamol")# Safe
