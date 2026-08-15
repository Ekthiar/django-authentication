from django.shortcuts import render, redirect
from . forms import RegisterForm, ProfileEditForm
from  django.contrib import messages
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm, SetPasswordForm, UserChangeForm

# Create your views here.
def signUp(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            form = RegisterForm(request.POST)
            if form.is_valid():
                form.save(commit=False)
                messages.success(request, "Account create successfully.")
                return redirect('signIn')
        else:
            form = RegisterForm()
        return render(request,'signup.html',{'form':form})
    else:
        return redirect()

def signIn(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data = request.POST)
        
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            name = user.first_name
            return render(request, 'profilePage.html',{'name':name})
    else:
        form = AuthenticationForm()
    return render(request, 'loginPage.html',{'form':form})

def profile(request):
    if request.user.is_authenticated:
        return render(request, 'profilePage.html',{'name':request.user.first_name})
    else:
        return redirect('signIn')


def logOut(request):
    logout(request)
    return redirect('signIn')


def pass_change(request):
    if request.method == 'POST':
        form = PasswordChangeForm( user = request.user, data = request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash( request, form.user)
            
            messages.success(request, "Your password has been changed successfully.")
            return redirect("profile")
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'change_pass.html',{'form': form})


def reset_change(request):
    if request.method == 'POST':
        form = SetPasswordForm( user = request.user, data = request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash( request, form.user)
            
            messages.success(request, "Your password has been successfully reset.")
            return redirect("profile")
    else:
        form = SetPasswordForm(request.user)
    return render(request, 'reset_password.html',{'form': form})



def edit_user(request):
    if request.user.is_authenticated:
        if request.method == "POST":
            form = ProfileEditForm(request.POST, instance=request.user)
            if form.is_valid():
                form.save()
                messages.success(request, " Profile updated successfully.")
                return redirect('profile')
        else:
            form = ProfileEditForm(instance = request.user)
        return render(request, 'user_update.html',{'form':form})
    else:
        return redirect('signIn')
