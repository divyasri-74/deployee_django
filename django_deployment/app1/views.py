from django.shortcuts import redirect, render

# Create your views here.
from app1.models import Employee

from app1.forms import employee_form

def new_employee(request):
    data=Employee.objects.all()
    form=employee_form()

    if request.method=='POST':
        form=employee_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home_page')
    
    context={
        'data':data,
        'form':form
    }
        
    return render(request,'home.html',context)