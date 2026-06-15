from django.shortcuts import render , redirect , HttpResponse 
from django.contrib.auth import authenticate, login , logout 
from django.contrib.auth.models import User , Group
from .forms import LoginForm , registerForm , EditeForm

def my_login_view(request):
    if request.user.is_authenticated:
        return redirect('blog_app:blog_home')
    if request.method == 'POST' :
        form = LoginForm(request.POST)
        if form.is_valid():
            user = User.objects.get(username = form.cleaned_data.get('username'))
            login(request, user)
            return redirect ('blog_app:blog_home')
        # username = request.POST["username"]
        # password = request.POST["password"]
        # user = authenticate(request, username=username, password=password)
        # if user is not None:
        #     login(request, user)  
        #     return redirect('blog_app:blog_home')
        
    else :
        form = LoginForm
        # else:
        #     return HttpResponse ( ' not found ')
    return render(request,'account/login.html' , {"form" : form} )

def my_logout_view(request):
    logout(request)
    return redirect('blog_app:blog_home')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('blog_app:blog_home')
    if request.method == 'POST' :
        form = registerForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            email = form.cleaned_data.get('email')
            user = User.objects.create_user(username, email, password)
            user.is_staff = False
            user.save()
            login(request, user)
            return redirect('blog_app:blog_home')
    else :
        form = registerForm

    return render(request,'account/register.html' , {"form" : form  } )

def Edite_info(request):
    if not request.user.is_authenticated:
        return redirect('blog_app:blog_home')
    user = request.user
    form = EditeForm(instance=user)
    if request.method == 'POST' :
        form = EditeForm(request.POST , instance=user)
        if form.is_valid():
            form.save()
            return redirect('blog_app:blog_home')
             
    return render(request,'account/edite_info.html' , {"form" : form  } )