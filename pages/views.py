from django.shortcuts import render
from django.http import HttpResponse

def home_page_view(request):
    return HttpResponse("Wellcome, to my personal website")

def about_page_view(request):
    context = {
        "firstname": "Arash",
        "lastname" : "Shakiba",
        "age": 19,
        "projectname": "Personal Website",
        "date": "2026/07/31"
    }
    return render(request, "pages/about.html", context)
