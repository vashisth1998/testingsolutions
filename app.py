import requests
import streamlit as st

st.set_page_config(page_title="Student Request Form", page_icon="📩", layout="centered")
st.title("Student Information & Request Form")
st.write("Fill in your details below and submit.")

# Paste the Access Key sent to your Gmail from https://web3forms.com
ACCESS_KEY = "fe06934d-0950-40ac-a7aa-b02d176d76bd"

with st.form("student_form", clear_on_submit=True):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Student Name *")
        course = st.text_input("Course & Semester *")
    with col2:
        roll_no = st.text_input("Roll Number *")
        student_email = st.text_input("Student Email *")

    request_type = st.selectbox(
        "Request Type *",
        ["Bonafide Certificate", "NOC / Recommendation", "Document Verification", "Other"],
    )
    details = st.text_area("Details / Information Needed *")

    submitted = st.form_submit_button("Send Request", type="primary", use_container_width=True)

    if submitted:
        if not (name and roll_no and course and student_email and details):
            st.error("Please fill in all required (*) fields.")
        else:
            payload = {
                "access_key": ACCESS_KEY,
                "subject": f"{name.strip()} ({roll_no.strip()}) - {request_type}",
                "from_name": name.strip(),        # Displays student's name in your inbox
                "replyto": student_email.strip(), # Hitting Reply emails the student directly
                "Student Name": name.strip(),
                "Roll Number": roll_no.strip(),
                "Course & Semester": course.strip(),
                "Student Email": student_email.strip(),
                "Request Type": request_type,
                "Details": details.strip(),
            }

            try:
                response = requests.post(
                    "https://api.web3forms.com/submit",
                    json=payload,
                    timeout=10,
                )
                result = response.json()
                if result.get("success"):
                    st.success("Your request has been sent successfully!")
                else:
                    st.error(f"Submission failed: {result.get('message', 'Unknown error')}")
            except Exception as e:
                st.error(f"Network error: {e}")
