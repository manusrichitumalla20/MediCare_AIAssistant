import streamlit as st
import re
import json

# ---------------- SYMPTOM AGENT ----------------
def symptom_agent(user_input):
    text = user_input.lower()

    symptom_data = {
        "headache": {
            "doctor": "Neurologist",
            "advice": "Take rest, avoid screens, stay hydrated.",
            "medicine": "Paracetamol",
            "diet": "Drink plenty of water, eat fruits like banana and apple."
        },
        "chest pain": {
            "doctor": "Cardiologist",
            "advice": "Avoid exertion and seek immediate medical help.",
            "medicine": "Do not self-medicate",
            "diet": "Low-fat diet, avoid oily and salty food."
        },
        "stomach pain": {
            "doctor": "Gastroenterologist",
            "advice": "Eat light food and avoid spicy meals.",
            "medicine": "Antacid",
            "diet": "Rice, curd, banana, boiled vegetables."
        },
        "back pain": {
            "doctor": "Orthopedic",
            "advice": "Avoid heavy lifting and maintain posture.",
            "medicine": "Pain relief gel / Paracetamol",
            "diet": "Milk, curd, leafy vegetables (calcium rich foods)."
        },
        "joint pain": {
            "doctor": "Orthopedic",
            "advice": "Apply warm compress and rest joints.",
            "medicine": "Ibuprofen",
            "diet": "Turmeric milk, nuts, omega-3 rich foods."
        },
        "tooth pain": {
            "doctor": "Dentist",
            "advice": "Avoid sweets and rinse mouth with warm salt water.",
            "medicine": "Pain reliever",
            "diet": "Soft foods, avoid sugary and hard foods."
        },
        "ear pain": {
            "doctor": "ENT Specialist",
            "advice": "Keep ear dry and avoid inserting objects.",
            "medicine": "Pain reliever",
            "diet": "Warm foods, avoid cold drinks."
        },
        "menstrual pain": {
            "doctor": "Gynecologist",
            "advice": "Apply heat and take adequate rest.",
            "medicine": "Ibuprofen",
            "diet": "Iron-rich foods, warm fluids, avoid junk food."
        },
        "urinary pain": {
            "doctor": "Urologist",
            "advice": "Drink plenty of water.",
            "medicine": "Consult doctor",
            "diet": "Water, coconut water, avoid spicy food."
        },
        "skin pain": {
            "doctor": "Dermatologist",
            "advice": "Avoid scratching and keep skin clean.",
            "medicine": "Antiseptic cream",
            "diet": "Vitamin-rich fruits, green vegetables."
        },
        "fever": {
            "doctor": "General Physician",
            "advice": "Rest, drink fluids, and monitor temperature.",
            "medicine": "Paracetamol",
            "diet": "Warm soups, fruits, coconut water."
        },
        "cough": {
            "doctor": "General Physician",
            "advice": "Avoid cold drinks and rest your throat.",
            "medicine": "Cough syrup",
            "diet": "Warm water, honey, ginger tea."
        }
    }

    for symptom, details in symptom_data.items():
        if symptom in text:
            return {
                "Agent": "Symptom Agent",
                "Detected Issue": symptom,
                "Recommended Doctor": details["doctor"],
                "Advice": details["advice"],
                "Medicine": details["medicine"],
                "Food Diet": details["diet"]
            }

    return {
        "Agent": "Symptom Agent",
        "Detected Issue": user_input,
        "Recommended Doctor": "General Physician",
        "Advice": "Please consult a doctor for proper diagnosis.",
        "Medicine": "Not prescribed",
        "Food Diet": "Balanced and light food recommended"
    }

# ---------------- APPOINTMENT AGENT ----------------
def appointment_agent(user_input):
    name_match = re.search(r"name is (\w+)", user_input, re.IGNORECASE)
    dept_match = re.search(r"appointment for (\w+)", user_input, re.IGNORECASE)
    date_match = re.search(r"on (\w+)", user_input, re.IGNORECASE)

    return {
        "Agent": "Appointment Agent",
        "Name": name_match.group(1).capitalize() if name_match else "Not provided",
        "Department": dept_match.group(1).capitalize() if dept_match else "Not provided",
        "Date": date_match.group(1).capitalize() if date_match else "Not provided",
        "Status": "Appointment request noted"
    }

# ---------------- INFO AGENT ----------------
def info_agent(user_input):
    return {
        "Agent": "Info Agent",
        "Hospital Timings": "9 AM – 8 PM",
        "Departments": [
            "Cardiology", "Neurology", "Orthopedics",
            "Gynecology", "Urology", "ENT",
            "Dermatology", "General Medicine"
        ],
        "Rules": "Carry ID card while visiting"
    }

# ---------------- ROUTER AGENT ----------------
def router_agent(user_input):
    text = user_input.lower()

    if any(word in text for word in ["pain", "fever", "headache", "cough", "ache"]):
        return symptom_agent(user_input)
    elif any(word in text for word in ["appointment", "book", "schedule"]):
        return appointment_agent(user_input)
    else:
        return info_agent(user_input)

# ---------------- STREAMLIT UI ----------------
st.set_page_config(page_title="MediCare Assistant", page_icon="🏥")

# 🏥 Add BPVM Hospital Logo
st.image("image.png", width=150)  # Use local file
# Or use URL:
# st.image("https://example.com/image.png", width=150)

st.title("HealthMate AI")
st.write("Ask about **symptoms**, **appointments**, or **hospital information**")

user_input = st.text_area(
    "Enter your query:",
    placeholder="Example: I have fever / I want to book an appointment for cardiology on Monday. My name is Ravi."
)

if st.button("Submit"):
    if user_input.strip() == "":
        st.warning("Please enter a query.")
    else:
        response = router_agent(user_input)
        st.subheader("Response")
        st.json(response)