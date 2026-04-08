from django import forms
from crud_app.models import Tbl_Employee

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Tbl_Employee
        fields = ['name', 'password', 'email', 'address', 'picture']
