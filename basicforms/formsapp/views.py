from django.shortcuts import render
from formsapp.forms import StudentForm
# Create your views here.

def index(request):
    form = StudentForm()

    if request.method =='POST':
        print('yes')
        form = StudentForm(request.POST)
        if form.is_valid():
            print("data is entered into cell")
            print(form.cleaned_data['name'])
            print(form.cleaned_data['age'])
            print(form.cleaned_data['phone'])
            print(form.cleaned_data['address'])
            print(form.cleaned_data['marks'])
            form.save()
    return render(request,"index.html",{'form':form})