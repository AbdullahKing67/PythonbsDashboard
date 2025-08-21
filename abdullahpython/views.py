from django.http import HttpResponse
from django.shortcuts import render
def print_hello(request):
    return HttpResponse("Hello World!")
def about(request):
    return render(request, "abdindex.html")
def info(request):
    data = {
        "name": "Abdullah Jan",
        "numofpics2bprinted": [1, 2, 3, 4]
    }
    return render(request, "abdinfo.html", data)
def signin(request):
    return render(request, "signin.html")

def dashboard(request):
    return render(request,"dashboard.html")

def blnk(request):
    return render(request, "blnk.html")

def btns(request):
    return render(request, "btns.html")

def crds(request):
    return render(request, "crds.html")

def chrts(request):
    return render(request, "chrts.html")

def forgotpass(request):
    return render(request, "forgotpass.html")

def signup(request):
    return render(request, "signup.html")

def tbls(request):
    return render(request, "tbls.html")

def utilanim(request):
    return render(request, "utilanim.html")

def utilborder(request):
    return render(request, "utilborder.html")

def utilcolor(request):
    return render(request, "utilcolor.html")

def utilother(request):
    return render(request, "utilother.html")

def fourzerofour(request):
    return render(request, "fourzerofour.html")