from django import forms

from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:

        model = Student

        fields = [
            'usn',
            'name',
            'dept',
            'grade'
        ]


class GradeUpdateForm(forms.Form):

    name = forms.CharField(max_length=50)

    grade = forms.CharField(max_length=2)