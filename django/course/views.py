from django.shortcuts import render
from .models import Course_Details

# Create your views here.
def home(request):
    courses = Course_Details.objects.all() #[{},{},{}] {% for course in courses %}
    return render(request,'index.html',{'courses':courses})