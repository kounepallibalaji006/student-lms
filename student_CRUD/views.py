from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse 
from .models import StudentDetails
from .forms import StudentForm
#API

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializer import StudentSerializer

# Homepage view
def homepage(request):
    students_list = StudentDetails.objects.all()

    context = {
        "students": students_list
    }

    return render(request, "homepage.html", context)



# Add student view
def add_student(request) :
        if request.method == "POST" :
                form = StudentForm(request.POST)
                if form.is_valid() :
                        form.save()
                        return redirect("homepage")
        
        form = StudentForm()
        context = {
                "form" : form
        }
        return render(request, "add_student.html", context)

def details(request, id) :
      student = get_object_or_404(StudentDetails,pk=id)
      form = StudentForm(instance=student)
      context = {
              "form" : form
      }
      return render(request, "view_details.html", context)

def delete_student(request,id):
       student = get_object_or_404(StudentDetails,pk=id)
       student.delete()
       return redirect("homepage")
def update_student(request, id):
    student = get_object_or_404(StudentDetails, pk=id)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect("homepage")
    else:
        form = StudentForm(instance=student)

    return render(request, "add_student.html", {"form": form})

#API creation
class StudentListCreateAPI(APIView):
      def get(self,request):
            students =StudentDetails.objects.all()
            serializer = StudentSerializer(students,many=True)
            return Response(serializer.data,status=status.HTTP_200_OK)
      
      def post(self , request) :
                serializer = StudentSerializer(data=request.data)
                if  serializer.is_valid() :
                        serializer.save()
                        return Response(serializer.data , 
                                        status=status.HTTP_201_CREATED)
                return Response(serializer.errors , 
                                status=status.HTTP_400_BAD_REQUEST)
      

class StudentRetriveUpdateDestroyAPI(APIView) :
        def patch(self , request , pk):
                student = get_object_or_404(StudentDetails, pk=pk)
                serializer = StudentSerializer(student , data=request.data , partial=True)
                if serializer.is_valid() :
                        serializer.save()
                        return Response(serializer.data , 
                                        status=status.HTTP_200_OK)
                return Response(serializer.errors , 
                                status=status.HTTP_400_BAD_REQUEST)      
      

      




            
