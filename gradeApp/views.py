from django.shortcuts import render, redirect

from .models import Student

from .forms import StudentForm, GradeUpdateForm


def add_student(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('view_students')

    else:

        form = StudentForm()

    return render(
        request,
        'add_student.html',
        {'form': form}
    )


def view_students(request):

    students = Student.objects.all()

    return render(
        request,
        'view_students.html',
        {'students': students}
    )


def update_grade(request):

    message = ""

    if request.method == "POST":

        form = GradeUpdateForm(request.POST)

        if form.is_valid():

            name = form.cleaned_data['name']

            new_grade = form.cleaned_data['grade']

            updated = Student.objects.filter(
                name__iexact=name
            ).update(
                grade=new_grade
            )

            if updated:

                message = "Grade updated successfully!"

            else:

                message = "Student not found."

    else:

        form = GradeUpdateForm()

    return render(
        request,
        'update_grade.html',
        {
            'form': form,
            'message': message
        }
    )