from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.contrib.auth.models import User
from userapp.models import Profile
from django.db.models import Q
from django.contrib import messages


# Create your views here.
@login_required
@never_cache
def admin_page(request):
    users=User.objects.all().exclude(is_superuser=True)
    search = request.GET.get('search', '')  # get search term from URL
    if search:
        users = User.objects.filter(
            Q(username__icontains=search)|
            Q(first_name__icontains=search)|
            Q(email__icontains=search)|
            Q(last_name__icontains=search))

    return render(request,'admin.html',{"users":users, "searchvalue": search})

def edit(request, id):
    user=User.objects.get(id=id)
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
        user.profile.mobile_no=mobile
        user.profile.address=address
        user.profile.save()
        user.save()
        print(user.profile.mobile_no)
        if image:
            user.profile.image=image
            user.profile.save()
        return redirect('admin')
    return render(request,'edit.html',{"user":user})

def delete_page(request,id):
    User.objects.get(id=id).delete()
    return redirect('admin')

def block(request, id):
    user=User.objects.get(id=id)
    user.is_active=False
    user.save()
    return redirect('admin')

def add_user(request):
    if request.method == 'POST':
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        mobile = request.POST.get("mobile")
        address = request.POST.get("address")
        if User.objects.filter(username=username).exists():
            messages.error(request,"User is already exits!")
            return redirect('admin') 
        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=fname,
            last_name=lname,
            email=email
        )
        profile=Profile.objects.create(user=user, mobile_no=mobile, address=address)
        return redirect('admin')
    return redirect('admin')




