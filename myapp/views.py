from django.http import HttpResponse
from django.shortcuts import render 
import datetime


def home(request):
    date= datetime.datetime.now()
   # print("test function is called from views")
    isActive = True
    name = "LearnCourses"
    list_of_courses = ["python","java","c++","c","javascript"]  
    student = {
        "name":"sanika",
        "age":20,
        "gender":"female"
    }

    data =  {
        "date" : date,
        "isActive" : isActive,
        "name" :  name,
        "list_of_courses" : list_of_courses,
        "student" : student,

    }   
    
    return render(request , "home.html" , data)

def about(request):
    #return HttpResponse("<h1>this is about page</h1>")
    return render(request , "about.html" , {})  


def service(request):
    #return HttpResponse("this is service page") 
    return render(request , "service.html" , {})