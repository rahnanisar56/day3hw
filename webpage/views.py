from django.shortcuts import render

def classroom(request):
    students = [
        {   'name': 'Ardra',
            'grade': 'A',
            'passed':True
        },
        {   'name': 'Divya',
            'grade': 'B',
            'passed':True
        },
        {
            'name': 'Diya',
            'grade': 'D',
            'passed':False
        }
        ]

    return render(request, "student.html", {"students": students})