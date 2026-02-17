from django.shortcuts import render
from .models import students

def show(request):
    all_students = students.objects.all()
    return render(request, 'show.html', {'mystudents': all_students})