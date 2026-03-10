from django import forms 
from formsapp.models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = "__all__"
    # name = forms.CharField(max_length=100)
    # age  = forms.IntegerField()
    # phone = forms.IntegerField()
    # address = forms.CharField(max_length=100)
    # marks = forms.IntegerField()

 

    # def clean_name(self):
    #     name = self.cleaned_data['name']

    #     if not name.isalpha():
    #         raise forms.ValidationError("Name should contain only alphabets")

    #     return name

    # def clean_age(self):
    #     age = self.cleaned_data['age']
    #     if age<=0:
    #         raise forms.ValidationError("age must be only poisitive integer")
    #     return age 
    # def clean_phone(self):
        # phone = self.cleaned_data['phone']
        # if len(str(phone))!=10:
        #     raise forms.ValidationError("phone number should be 10 digit")
        # return phone
    
    