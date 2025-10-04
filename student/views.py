from django.shortcuts import render,redirect
from django.contrib.auth.forms import AuthenticationForm,UserCreationForm,PasswordChangeForm

from django.contrib.auth import login,logout,update_session_auth_hash
from django.http import HttpResponse
from django.contrib import messages
from accounts.models import details
from django.contrib.auth.models import Group

# Create your views here.
def login_student(request):
 
    if request.method=="POST":
        form=AuthenticationForm(request,request.POST)
        if form.is_valid():
            user=form.get_user()
            if user is not None and user.groups.filter(name='students').exists():
                pas=user.username
                login (request,user)
                return redirect(f'profile/{pas}')
            
    else:

        form=AuthenticationForm()

    return render(request,"studentlogin.html",{'form':form})


def reg(request):
    if request.method == "POST":
        user = UserCreationForm(request.POST)
        userna = details.objects.values_list('roll_number', flat=True)
        name1 = request.POST.get('username')
        if name1 in userna:
            if user.is_valid():
                form=user.save()
                grou=Group.objects.get(name='students')
                form.groups.add(grou)
                form.save()
                return redirect('/home/login_student/')
        else:
            
            user.add_error('username', "Roll number not found in database")

    
        return render(request, 'studentregister.html', {'user': user})
    else:
        user = UserCreationForm()
    return render(request, 'studentregister.html', {'user': user})

def logout_view(request,roll_number):
    logout(request)
    return redirect('/home/login_student/')
