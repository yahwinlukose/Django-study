from django.shortcuts import render
from .models import Student
from .models import Teacher



def homePage(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        student = Student(name=name)
        student.save()
    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})  
def TeacherPage(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        subject = request.POST.get('subject')
        teacher = Teacher(name=name, subject=subject)
        teacher.save()
    teachers = Teacher.objects.all()
    return render(request, 'teacher.html', {'teachers': teachers})        