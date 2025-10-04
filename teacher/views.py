from django.shortcuts import render,redirect,get_object_or_404
from accounts.models import details
from django.template import loader
from django.contrib.auth.forms import AuthenticationForm
from django.http import HttpResponse
from django.contrib.auth import login,logout
from .modeform import DetailsForm
# Create your views here.
def teacherlogin(request):
    if request.method=="POST":
        user=AuthenticationForm(request,request.POST)
        if user.is_valid():
            users=user.get_user()
            if users is not None and users.groups.filter(name='teachers').exists():
                login(request,users)
                return redirect('/home/login_teacher/table/')
    else :
        user=AuthenticationForm()
    

    return render(request,"teacherlogin.html",{'user':user})
def edit(request, id):
    user = get_object_or_404(details, id=id)
    if request.method == "POST":
        form =DetailsForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('/home/login_teacher/table/')
        else:
            # Return page with errors
            return render(request, 'edit.html', {'form': form,'user':user})
    else:
        form = DetailsForm(instance=user)
    return render(request, 'edit.html', {'form': form,'user':user})
