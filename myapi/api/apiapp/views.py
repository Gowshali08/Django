from django.shortcuts import render
import requests
# Create your views here.
def home(request):
    response = requests.get("https://jsonplaceholder.typicode.com/users")

    details = response.json()
    #print(details)
    return render(request,"home.html",{'details':details})

def index(request):
    response = requests.get("https://www.apicountries.com/countries")

    details = response.json()

    return render(request,"index.html",{'details':details})