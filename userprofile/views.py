from django.contrib.auth.forms import UserCreationForm 
from django.shortcuts import render, redirect

from django.contrib.auth.decorators import login_required 

from .models import Userprofile




@login_required
def signup(request):
    form = UserCreationForm()
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        
        if form.is_valid():
            user = form.save()

            Userprofile.object.create(user=user)
            
            return redirect('/log-in/')
        else:
            form = UserCreationForm()
        
    return render(request, 'userprofile/signup.html', {
        'form': form 
    })


@login_required
def myaccount(request):
    return render(request, 'userprofile/myaccount.html')