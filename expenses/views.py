from django.shortcuts import render,redirect
from .models import Expense
from django.contrib import messages
# Create your views here.
def dashboard(request):
    expenses=Expense.objects.all().order_by('-date')
    total=sum(e.amount for e in expenses)
    return render(request,'dashboard.html',{'expenses':expenses,'total':total})

def add_expense(request):
    if request.method=='POST':
        title=request.POST.get('title')
        amount=request.POST.get('amount')
        category=request.POST.get('category')
        Expense.objects.create(title=title,amount=amount,category=category)
        return redirect("/")
    return render(request,'add.html')

def edit_expense(request,id):
    expense=Expense.objects.get(id=id)
    if request.method=="POST":
        expense.title=request.POST.get('title')
        expense.amount=request.POST.get('amount')
        expense.category=request.POST.get('category')
        expense.save()
        messages.success(request,f"{expense.title} updated successfully! ")
        return redirect("/")
    return render(request,'edit.html',{"expense":expense})

def delete_expense(request,id):
    expense=Expense.objects.get(id=id)
    name=expense.title
    expense.delete()
    messages.success(request,f"{name} deleted successfully! ")
    return redirect('/')