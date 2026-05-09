from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import *
from .forms import *
from django.contrib.auth import authenticate,login,logout

 
# Create your views here.
def home(request):
    tasks = Task.objects.filter(user=request.user)  # only show current user's tasks
    if request.method == 'POST':
        form = Todoform(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('home')
    else:
        form = Todoform()
    return render(request, 'home.html', {'tasks': tasks, 'form': form})


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})




def loginview(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username = username,password = password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return HttpResponse("Invalid username or password")
    return render(request,"login.html")

def logoutuser(request):
    logout(request)
    return redirect('login') 



from django.contrib.auth.decorators import login_required

@login_required
def task_create(request):
    if request.method == 'POST':
        form = Todoform(request.POST)
        if form.is_valid():
            task = form.save(commit=False)  # don’t save yet
            task.user = request.user        # attach the current user
            task.save()
            return redirect('task_list')
    else:
        form = Todoform()
    return render(request, 'task_form.html', {'form': form})

@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user)  # only current user's tasks
    return render(request, "tasklist.html", {'tasks': tasks})




def task_update(request, pk):
    task = Task.objects.get(pk=pk)   
    if request.method == 'POST':
        form = Todoform(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = Todoform(instance=task)
    return render(request, 'task_form.html', {'form': form})


def task_delete(request, pk):
    task = Task.objects.get(pk=pk)  
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'task_dlt.html', {'task': task})



