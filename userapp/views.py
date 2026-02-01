from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login, logout
from .models import Profile
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.contrib import messages

# Create your views here.
@never_cache
def login_page(request):
    if request.user.is_authenticated and not request.user.is_superuser:
        return redirect('home')
    if request.method == 'POST':
        username=request.POST.get("username")
        password=request.POST.get("password")
        user=authenticate(username = username,password=password)
        if user and user.is_active:
            if user.is_superuser:
                login(request,user)
                return redirect('admin')
            login(request,user)
            return redirect('home')
        else:
            print(messages)
            messages.error(request,"Invalid username or password!!")
            return redirect('login')
    return render(request, 'login.html')

def signup_page(request):
    if request.method == 'POST':
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password') 
        if User.objects.filter(username=username).exists():
            messages.error(request,"Username alraedy exits!")
            return redirect('signup') 
        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=fname,
            last_name=lname,
            email=email
        )
        return redirect('login')
    return render(request, 'signup.html')

@login_required
@never_cache
def home(request):
    user=request.user
    return render(request, 'home.html',{'user':user})

@login_required
def logout_page(request):
    logout(request)
    return redirect('login')

def forgotpassword_page(request):
    if request.method == 'POST':
        username=request.POST.get("username")
        password=request.POST.get("password")
        if User.objects.filter(username=username).exists():
            user=User.objects.get(username=username)
            user.password=password
            user.save()
            return redirect('login')
        else:
            messages.error(request,"Invalid Username")
    return render(request, 'forgot.html')

@login_required
def update_page(request):
    user=request.user 
    if request.method == 'POST':
        fname=request.POST.get("fname")
        lname=request.POST.get("lname")
        email=request.POST.get("email")
        mobile=request.POST.get("mobile")
        address=request.POST.get("address")
        image=request.FILES.get("image")
        user.first_name=fname
        user.last_name=lname
        user.email=email
        profile, created=Profile.objects.get_or_create(user=user)
        profile.mobile_no=mobile
        profile.address=address
        profile.save()
        user.save()
        if image:
            profile.image=image
            profile.save()
        return redirect('home')
    
    return render(request, 'update.html',{"user":user})