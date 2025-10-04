from django.shortcuts import render,redirect,get_object_or_404

# Create your views here.
from django.http import HttpResponse
from django.template import loader
from .models import details
from teacher.modeform import DetailsForm
from django.contrib.auth import logout,update_session_auth_hash,get_user_model
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib import messages


def profile(request,roll_number):
    members=details.objects.all().get(roll_number=roll_number)
    template=loader.get_template('profile.html')
    context={
        'members':members
    }
    return HttpResponse(template.render(context,request))



def detail(request):
    members=details.objects.all().order_by('roll_number').values()
    template=loader.get_template('table.html')
    context={
        'members':members
    }
    return HttpResponse(template.render(context,request))
def new_user(request):
    if request.method == "POST":
        form = DetailsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/home/login_teacher/table/')
    else:
        form = DetailsForm()  
    return render(request, 'new_user.html', {'form': form})
def logout_views(request):
    logout(request)
    return redirect("/home/login_teacher/")
def passwordchange(request,roll_number):
    use=get_object_or_404(details,roll_number=roll_number)
    if request.method == 'POST':
       
        

        form = PasswordChangeForm(request.user,request.POST)
        if form.is_valid():
            user = form.save()  
            update_session_auth_hash(request, user)  
            messages.success(request, 'Your password was successfully updated!')
            return redirect(f"/home/login_student/profile/{roll_number}/") 
        else:
            messages.error(request, 'Please correct the error below.')
    else:
        form = PasswordChangeForm(request)

    return render(request,'passwordchange.html', {'form': form,'use':use})
def password_change(request):
    if request.method=="POST":
        form=PasswordChangeForm(request.user,request.POST)
        if form.is_valid():
            user=  form.save()
            update_session_auth_hash(request,user)
            return redirect('/home/login_teacher/table/')
        else:
            messages.error(request,'infomation is incorrerct')
    else:
        form=PasswordChangeForm(request)
    return render(request,'password_change.html',{'form':form})

def rem(request,roll_number):
    User=get_user_model()
    
    stud=get_object_or_404(details,roll_number=roll_number)
    
    stud.delete()
    if User.objects.filter(username=roll_number).exists():

         user=User.objects.get(username=roll_number)
         user.delete() 
    
    return redirect('/home/login_teacher/table/')


    


