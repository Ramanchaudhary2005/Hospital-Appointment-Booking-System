doctors = [
    {"name": "Dr. Sharma", "specialization": "Cardiology"},
    {"name": "Dr. Verma", "specialization": "Dermatology"},
    {"name": "Dr. Nair", "specialization": "Orthopedics"},
]

def search_by_specialization(specialization):
    return [d for d in doctors if d["specialization"].lower() == specialization.lower()]
