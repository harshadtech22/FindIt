from django.shortcuts import render # type: ignore

# Create your views here.
def home(req):
    return render(req, 'home.html')