import streamlit as st
import requests
import pandas as pd
from typing import Optional
import os

# Configuration - use environment variable for Docker, fallback to localhost
API_URL = os.getenv("API_URL", "http://localhost:8000/api")
name = os.getenv("name", "frontend123")

# Page configuration
st.set_page_config(
    page_title="Student Management System",
    page_icon="📚",
    layout="wide"
)

st.title(f"Student Management System - {name}")

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
    }
    div[data-testid="stMetricValue"] {
        font-size: 28px;
    }
    </style>
    """, unsafe_allow_html=True)

# Title
st.title("📚 Student Management System")
st.markdown("---")

# Initialize session state
if 'edit_mode' not in st.session_state:
    st.session_state.edit_mode = False
if 'edit_student_id' not in st.session_state:
    st.session_state.edit_student_id = None
if 'refresh' not in st.session_state:
    st.session_state.refresh = False

# Helper functions
def get_all_students():
    """Fetch all students from the API"""
    try:
        response = requests.get(f"{API_URL}/students")
        if response.status_code == 200:
            return response.json()
        return []
    except Exception as e:
        st.error(f"Error fetching students: {str(e)}")
        return []

def get_student(student_id: int):
    """Fetch a specific student from the API"""
    try:
        response = requests.get(f"{API_URL}/students/{student_id}")
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        st.error(f"Error fetching student: {str(e)}")
        return None

def create_student(name: str, email: str, age: int, course: str, phone: Optional[str] = None):
    """Create a new student"""
    try:
        data = {
            "name": name,
            "email": email,
            "age": age,
            "course": course,
            "phone": phone if phone else None
        }
        response = requests.post(f"{API_URL}/students", json=data)
        if response.status_code == 200:
            st.success("✅ Student added successfully!")
            st.session_state.refresh = True
            return True
        else:
            error_detail = response.json().get("detail", "Unknown error")
            st.error(f"❌ Error: {error_detail}")
            return False
    except Exception as e:
        st.error(f"❌ Error creating student: {str(e)}")
        return False

def update_student(student_id: int, name: str, email: str, age: int, course: str, phone: Optional[str] = None):
    """Update a student"""
    try:
        data = {
            "name": name,
            "email": email,
            "age": age,
            "course": course,
            "phone": phone if phone else None
        }
        response = requests.put(f"{API_URL}/students/{student_id}", json=data)
        if response.status_code == 200:
            st.success("✅ Student updated successfully!")
            st.session_state.edit_mode = False
            st.session_state.edit_student_id = None
            st.session_state.refresh = True
            return True
        else:
            error_detail = response.json().get("detail", "Unknown error")
            st.error(f"❌ Error: {error_detail}")
            return False
    except Exception as e:
        st.error(f"❌ Error updating student: {str(e)}")
        return False

def delete_student(student_id: int):
    """Delete a student"""
    try:
        response = requests.delete(f"{API_URL}/students/{student_id}")
        if response.status_code == 200:
            st.success("✅ Student deleted successfully!")
            st.session_state.refresh = True
            return True
        else:
            st.error("❌ Error deleting student")
            return False
    except Exception as e:
        st.error(f"❌ Error deleting student: {str(e)}")
        return False

# Sidebar for adding/editing students
with st.sidebar:
    st.header("🎓 Student Form")
    
    # Form title based on mode
    if st.session_state.edit_mode:
        st.subheader("Edit Student")
        student_data = get_student(st.session_state.edit_student_id)
        if student_data:
            default_name = student_data['name']
            default_email = student_data['email']
            default_age = student_data['age']
            default_course = student_data['course']
            default_phone = student_data['phone'] or ""
        else:
            st.error("Student not found")
            st.session_state.edit_mode = False
            st.rerun()
    else:
        st.subheader("Add New Student")
        default_name = ""
        default_email = ""
        default_age = 18
        default_course = ""
        default_phone = ""
    
    # Form
    with st.form(key="student_form", clear_on_submit=True):
        name = st.text_input("Name *", value=default_name, placeholder="Enter student name")
        email = st.text_input("Email *", value=default_email, placeholder="student@example.com")
        age = st.number_input("Age *", min_value=1, max_value=150, value=default_age)
        course = st.text_input("Course *", value=default_course, placeholder="Enter course name")
        phone = st.text_input("Phone", value=default_phone, placeholder="Optional")
        
        col1, col2 = st.columns(2)
        with col1:
            submit = st.form_submit_button("💾 Save" if st.session_state.edit_mode else "➕ Add")
        with col2:
            if st.session_state.edit_mode:
                cancel = st.form_submit_button("❌ Cancel")
                if cancel:
                    st.session_state.edit_mode = False
                    st.session_state.edit_student_id = None
                    st.rerun()
        
        if submit:
            if not name or not email or not course:
                st.error("Please fill in all required fields (*)")
            else:
                if st.session_state.edit_mode:
                    if update_student(st.session_state.edit_student_id, name, email, age, course, phone):
                        st.rerun()
                else:
                    if create_student(name, email, age, course, phone):
                        st.rerun()

# Main content area
students = get_all_students()

# Display statistics
if students:
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Students", len(students))
    with col2:
        avg_age = sum(s['age'] for s in students) / len(students)
        st.metric("Average Age", f"{avg_age:.1f}")
    with col3:
        unique_courses = len(set(s['course'] for s in students))
        st.metric("Unique Courses", unique_courses)
    
    st.markdown("---")

# Display students
st.header("📋 Student List")

if not students:
    st.info("No students found. Add your first student using the form on the left!")
else:
    # Convert to DataFrame for better display
    df = pd.DataFrame(students)
    df = df[['id', 'name', 'email', 'age', 'course', 'phone']]
    df.columns = ['ID', 'Name', 'Email', 'Age', 'Course', 'Phone']
    df['Phone'] = df['Phone'].fillna('N/A')
    
    # Display as a table with action buttons
    for idx, student in enumerate(students):
        with st.expander(f"🎓 {student['name']} - {student['course']}", expanded=False):
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.write(f"**ID:** {student['id']}")
                st.write(f"**Name:** {student['name']}")
                st.write(f"**Email:** {student['email']}")
                st.write(f"**Age:** {student['age']}")
                st.write(f"**Course:** {student['course']}")
                st.write(f"**Phone:** {student['phone'] or 'N/A'}")
            
            with col2:
                if st.button("✏️ Edit", key=f"edit_{student['id']}"):
                    st.session_state.edit_mode = True
                    st.session_state.edit_student_id = student['id']
                    st.rerun()
                
                if st.button("🗑️ Delete", key=f"delete_{student['id']}"):
                    if delete_student(student['id']):
                        st.rerun()
    
    st.markdown("---")
    
    # Show full table
    st.subheader("📊 Complete Data Table")
    st.dataframe(df, use_container_width=True, hide_index=True)

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>Student Management System - Built with Streamlit & FastAPI</div>",
    unsafe_allow_html=True
)
