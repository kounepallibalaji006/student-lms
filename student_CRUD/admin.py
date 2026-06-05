from django.contrib import admin
from .models import StudentDetails



class StudentAdmin(admin.ModelAdmin):
    list_display=("student_name","email","course","enrollment_date")
    search_fields=("email","course","enrollment_date")
    list_filter=("course",)
admin.site.register(StudentDetails,StudentAdmin)    
    