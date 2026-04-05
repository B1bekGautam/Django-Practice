from django.shortcuts import render,redirect
from .models import User
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def home(request):
    context={}

    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')
        
        User.objects.create(name=name,age=age)

    users = User.objects.all()

    context = {
            "users": users,
        }

    return render(request, 'core/form.html', context)


def delete_user(request, id):
    user = User.objects.get(id=id)
    
    user.delete()
    return redirect("home")



def update_user(request, id):
    user = User.objects.get(id=id)

    if request.method == "POST":
        user.name = request.POST.get('name')
        user.age = request.POST.get('age')
        user.save()
        return redirect('home')

    context = {
        "user": user
    }

    return render(request, "core/update.html", context)



def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request,username=username,password=password)
        
        if user is not None:
            login(request,user)
            return redirect("home")
        else:
            return render(request,'core/login.html',{"error":"error login, wrong credentials"})
    return render(request,'core/login.html')



def user_logout(request):
    logout(request)
    return redirect('login')