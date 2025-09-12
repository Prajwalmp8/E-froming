from django.shortcuts import render,redirect
from django.contrib.auth.models import User,auth
from django.http import HttpResponseRedirect
from django.contrib import messages
from .models import products

# Create your views here.
def index(request):
    return render(request,"index.html")
def product(request):
    p=products.objects.all()
    return render(request,"product.html",{'p':p})
def contact(request):
    return render(request,"contact.html")
def blog(request):
    return render(request,"blog.html")
def about(request):
    return render(request,"about.html")
def login(request):
    if request.method=="POST":
        un=request.POST['username']
        ps=request.POST['password']
        user=auth.authenticate(username=un,password=ps)
        if user is not None:
            auth.login(request,user)
            return HttpResponseRedirect('index')
        else:
            messages.info(request,"Invalid Credentials")
            return render(request,"login.html")
    return render(request,"login.html")
def reg(request):
    if request.method=="POST":
        p=request.POST['fname']
        r=request.POST['lname']
        a=request.POST['Username']
        j=request.POST['email']
        w=request.POST['password']
        l=request.POST['ppassword']
        if w==l:
            if User.objects.filter(username=a).exists():
                messages.info(request,"Username Exists")
                return render(request,"reg.html")
            elif User.objects.filter(email=j).exists():
                messages.info(request,"Email Exist")
                return render(request,"reg.html")
            else:
                
             user=User.objects.create_user(first_name=p,last_name=r,username=a,email=j,password=w)
             user.save()
             return HttpResponseRedirect('login')
        else:
              messages.info(request,"password not matching")
              return render(request,"reg.html")
           
    else:
             return render(request,"reg.html")
        
        
    return render(request,"reg.html")
def adminlogin(request):
    error=""
    if request.method=="POST":
        unn=request.POST['username']
        pss=request.POST['password']
        user=auth.authenticate(username=unn,password=pss)
        print(unn,pss)
        try:
            if user.is_staff:
                auth.login(request,user)
                error = "yes"
                print(error)
            else:
                error = "not"
        except:
            error = "not"
    d={'error':error}
    return render(request,"adminlogin.html",d)
    return render(request,"adminlogin.html")








