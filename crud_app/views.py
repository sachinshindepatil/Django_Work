from django.shortcuts import render, redirect, get_object_or_404
from crud_app.models import Tbl_Employee
# from .models import *
from crud_app.forms import EmployeeForm
# Create your views here.

def create_employee(request):
    if request.method == "POST":
        name = request.POST.get('name')
        password = request.POST.get('password')
        email = request.POST.get('email')
        address = request.POST.get('address')
        picture = request.FILES.get('picture')

        employee = Tbl_Employee(
            name=name,
            password=password,
            email=email,
            address=address,
            picture=picture
        )
        employee.save()
        return redirect('employee-list')  # redirect to some page after saving

    return render(request, 'create_employee.html')

def employee_list(request):
    employees = Tbl_Employee.objects.all()
    return render(request, 'employee_list.html', {'employees': employees})

# Edit Employee
def edit_employee(request, emp_id):
    employee = get_object_or_404(Tbl_Employee, pk=emp_id)
    if request.method == "POST":
        employee.name = request.POST.get('name')
        employee.email = request.POST.get('email')
        employee.password = request.POST.get('password')
        employee.address = request.POST.get('address')

        if request.FILES.get('picture'):
            employee.picture = request.FILES['picture']

        employee.save()
        return redirect('employee-list')

    return render(request, 'create_employee.html', {'employee': employee, 'is_edit': True})



# Delete Employee
def delete_employee(request, emp_id):
    employee = get_object_or_404(Tbl_Employee, pk=emp_id)  # FIXED here
    if request.method == "POST":
        employee.delete()
        return redirect('employee-list')
    return render(request, 'confirm_delete.html', {'employee': employee})