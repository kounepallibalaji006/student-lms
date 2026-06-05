from django import forms
from .models import StudentDetails

class StudentForm(forms.ModelForm):
    class Meta:
        model = StudentDetails
        fields = ["student_name", "email", "course", "enrollment_date"]