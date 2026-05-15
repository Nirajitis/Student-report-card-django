from django.shortcuts import render, redirect
from .models import Student, Marks, Subject
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required

def report_card(request):

    data = None

    if request.method == "POST":

        name = request.POST.get('name')
        roll_no = request.POST.get('roll_no')

        try:
            student = Student.objects.get(
                name=name,
                roll_no=roll_no
            )

            data = Marks.objects.filter(student=student)

        except Student.DoesNotExist:
            data = "No student found"

    return render(request, 'report.html', {'data': data})

@login_required
def add_student(request):

    if request.method == "POST":

        name = request.POST.get('name')
        roll_no = request.POST.get('roll_no')
        standard = request.POST.get('standard')

        Student.objects.create(
            name=name,
            roll_no=roll_no,
            standard=standard
        )

    return render(request, 'add_student.html')

@login_required
def add_subject(request):
    
    if request.method == "POST":

        name = request.POST.get('name')

        Subject.objects.create(
            name=name
        )
    
    return render(request, 'add_subject.html')

@login_required
def add_marks(request):

    students = Student.objects.all()
    subjects = Subject.objects.all()

    if request.method == "POST":

        student_id = request.POST.get('student')
        subject_id = request.POST.get('subject')
        marks = request.POST.get('marks')

        student = Student.objects.get(id=student_id)
        subject = Subject.objects.get(id=subject_id)

        Marks.objects.create(
            student=student,
            subject=subject,
            marks=marks
        )

        return redirect('/add-marks/')

    return render(request, 'add_marks.html', {
        'students': students,
        'subjects': subjects
    })

from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def teacher_login(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('/add-marks/')

    return render(request, 'login.html')