from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponseRedirect,HttpResponse
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .forms import SignUP,profileUpdateForm,userUpdateform
from .models import profilemodel
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.forms import AuthenticationForm,PasswordChangeForm
from blog.models import Comment

# Create your views here.
#SignUp views page
def sign_up(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method=='POST':
        form=SignUP(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"SignUp successfully")
            return redirect('loginView')
    else:
        form=SignUP()
    context={'form':form}
    return render(request,'users/signup.html',context)

#Login views page
def login_page(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
       form=AuthenticationForm(request=request, data=request.POST)
       if form.is_valid():
            username=form.cleaned_data.get('username')
            password=form.cleaned_data.get('password')
             #verify username and password is correct or not
            user=authenticate(username=username,password=password)
            # login
            if user is not None:
                login(request,user)
                return redirect('home')
    else:
        form=AuthenticationForm()
    context={'form':form}
    return render(request,'users/login.html',context)


# profile view
@login_required
def profile(request,username):
    # fatching user profile from database
    user_profile=get_object_or_404(profilemodel ,user__username=username)
    if request.method=='POST':
        p_form=profileUpdateForm(request.POST, request.FILES, instance=request.user.profilemodel)
        u_form=userUpdateform(request.POST, instance=request.user )
        if p_form.is_valid() and u_form.is_valid():
           p_form.save()
           u_form.save()
    else:
        p_form=profileUpdateForm(instance=request.user.profilemodel)
        u_form=userUpdateform(instance=request.user)
    context={
                'p_form':p_form,
                'u_form':u_form,
                'user_profile':user_profile,

            }
    return render(request,'users/profile.html', context)

#change password
def passwordchange(request):
    if request.method=="POST":
        form=PasswordChangeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('profile')
        pass
# logout view
@login_required
def logoutView(request):
    logout(request)
    return render(request,'users/logout.html')
