import streamlit as st
import requests

# 🚨 AAPKA LIVE COLAB LINK MAINE YAHAN PASTE KAR DIYA HAI
BACKEND_API_URL = "https://scribing-makeshift-iodine.ngrok-free.dev/predict" 

# Page Configuration
st.set_page_config(page_title="Student Performance Predictor", page_icon="🎓", layout="centered")

st.title("🎓 Student Performance Predictor")
st.write("Yeh UI VS Code se chal raha hai aur iska brain (Model) Google Colab par live hai!")
st.markdown("---")

# User Input Form
with st.form("student_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        student_age = st.selectbox("Student Age", ["18", "19-22", "23-25", "26+"])
        sex = st.selectbox("Sex", ["Male", "Female"])
        high_school_type = st.selectbox("High School Type", ["Private", "State", "Other"])
        scholarship = st.selectbox("Scholarship", ["None", "25%", "50%", "75%", "100%", "nan"])
        additional_work = st.selectbox("Additional Work", ["Yes", "No"])
        sports_activity = st.selectbox("Sports Activity", ["Yes", "No"])
        transportation = st.selectbox("Transportation", ["Private", "Bus", "Other"])
        
    with col2:
        weekly_study_hours = st.slider("Weekly Study Hours", min_value=0, max_value=30, value=5)
        attendance = st.selectbox("Attendance", ["Always", "Sometimes", "Never"])
        reading = st.selectbox("Reading Habits", ["Yes", "No"])
        notes = st.selectbox("Takes Notes", ["Yes", "No"])
        listening_in_class = st.selectbox("Listening in Class", ["Yes", "No"])
        project_work = st.selectbox("Project Work", ["Yes", "No"])

    # Form Submit Button
    submitted = st.form_submit_with_button("Predict Grade")

# Jab user submit karega
if submitted:
    # Backend API ko bhejne ke liye data format
    payload = {
        "Student_Age": student_age,
        "Sex": sex,
        "High_School_Type": high_school_type,
        "Scholarship": scholarship,
        "Additional_Work": additional_work,
        "Sports_activity": sports_activity,
        "Transportation": transportation,
        "Weekly_Study_Hours": int(weekly_study_hours),
        "Attendance": attendance,
        "Reading": reading,
        "Notes": notes,
        "Listening_in_Class": listening_in_class,
        "Project_work": project_work
    }
    
    with st.spinner("Google Colab Model se prediction li ja rahi hai..."):
        try:
            # Colab Server ko data bhej rahe hain
            response = requests.post(BACKEND_API_URL, json=payload)
            
            if response.status_code == 200:
                result = response.json()
                if result.get("status") == "success":
                    st.success(f"### 🎉 Predicted Student Grade: **{result.get('predicted_grade')}**")
                else:
                    st.error("Backend se prediction processed nahi ho saki.")
            else:
                st.error(f"Error: Backend server responded with status code {response.status_code}")
        except Exception as e:
            st.error(f"Colab se connect nahi ho paya. Kripya check karein ki Colab mein cell run ho raha hai.\nDetails: {e}")
