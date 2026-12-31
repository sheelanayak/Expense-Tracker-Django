from django.shortcuts import render,redirect
from .models import UserProfileModel,ExpenseModel
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model,authenticate,login,logout
from django.urls import reverse
from datetime import date, timedelta
from django.contrib import messages

# Create your views here.


def ini_view(request):
    return render(request,'ini_view.html')

def see_view(request):
    if request.method == 'POST':
        if ExpenseModel.objects.filter(name=request.POST.get('name')).exists():
            return redirect('search_view', request.POST.get('name'))
        else:
            return redirect('see_view')
    return render(request,'see.html')

def search_view(request,name):
    expenses = ExpenseModel.objects.filter(name=name)
    
    return render(request,'search.html',{'expenses': expenses})

def aboutus_view(request):
    return render(request,'aboutus.html')


def balance_view(request):
    profile = UserProfileModel.objects.filter(user=request.user).first()
    
    if request.method == "POST":
        balance = request.POST.get('balance')
        expenses = request.POST.get('expenses')

        if profile:
            # Update only if balance and expenses are valid floats
            if balance is not None:
                try:
                    profile.balance = float(balance)
                except ValueError:
                    pass  # You can add a message or handle invalid data
            if expenses is not None:
                try:
                    profile.expenses = float(expenses)
                except ValueError:
                    pass
            profile.save()
        else:
            # Create new profile with balance and expenses
            try:
                UserProfileModel.objects.create(
                    user=request.user, 
                    balance=float(balance) if balance is not None else 0.0,
                    expenses=float(expenses) if expenses is not None else 0.0
                )
            except ValueError:
                # Handle creation error if conversion fails
                pass

        return redirect('home_view')

    return render(request, 'balance.html', context={"profile": profile})






@login_required(login_url='login_view')
def home_view(request):
    profile = UserProfileModel.objects.filter(user = request.user).first()

    today = date.today()
    first_day_of_month = today.replace(day=1)
    last_day_of_month = (first_day_of_month + timedelta(days=32)).replace(day=1) - timedelta(days=1)
        
    expenses = ExpenseModel.objects.filter(user = request.user,date__gte=first_day_of_month, date__lte=last_day_of_month).order_by('-created_at')
    
    if request.method == "POST":
        name = request.POST.get('name')
        loss = request.POST.get('loss')   
        profit = request.POST.get('profit')
        try:
            loss = float(loss) if loss else 0
        except ValueError:
            loss = 0
        
        try:
            profit = float(profit) if profit else 0
        except ValueError:
            profit = 0
        description = request.POST.get('description')
        
        expense = ExpenseModel(user=request.user,name=name , you_give=loss ,you_get=profit ,description=description)
        expense.save()
        

        if loss>=0:
            profile.balance -= loss
            profile.expenses += loss
        else:
            pass

        if profit>=0:
            profile.balance +=profit
        else:
            pass

        profile.save()
        return redirect('home_view')
    
    

    if request.user.is_authenticated:
         
        return render(request, 'home.html', context={"data": request.user,'profile' : profile, 'expenses' : expenses,'start_date': first_day_of_month,'end_date': last_day_of_month,})
    else:
        return redirect('login_view')
    

    

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        balance = request.POST.get('balance')
        user_instance = authenticate( username=username, password=password)
        if user_instance is not None:
            login(request,user_instance)
            return redirect('home_view')
        else:
            print("Invalid Usename and password")
            return redirect('login_view')
        
    return render(request,'login.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')

        user_instance = get_user_model().objects.create(username=username,email=email)
        user_instance.set_password(password)
        user_instance.save()
        UserProfileModel.objects.create(user=user_instance)
        return redirect('login_view')

    return render(request,"register.html")

def logout_view(request):
    logout(request)
    return redirect('login_view')

def info_view(request):
    expenses = ExpenseModel.objects.filter(user=request.user).first()
    
    if request.method == "POST":
        if 'delete' in request.POST:
            if expenses:
                expenses.delete()
            return redirect('home_view')
        name = request.POST.get('name')
        you_give = request.POST.get('you_give')
        you_get = request.POST.get('you_get')

        if expenses:
            if name is not None:
                expenses.name = str(name)
            if you_give is not None:
                expenses.you_give = float(you_give)
            if you_get is not None:
                expenses.you_get = float(you_get)
            expenses.save()
        else:
            ExpenseModel.objects.create(user=request.user, name=name, you_give=you_give,you_get=you_get)
        
        return redirect('home_view')

    return render(request, 'info.html', context={"expenses": expenses})
