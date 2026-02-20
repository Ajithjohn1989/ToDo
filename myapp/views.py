from django.shortcuts import render,redirect
from myapp.models import todo
from django.http import HttpResponse


# Create your views here.
def home(request):
    ts=todo.objects.all()
    print(ts)
    
    
    context={"name":"Ebin","tasks":ts}
    return render(request,"index.html",context)

def addTask(request):
    if request.method=="POST":
        t=request.POST["task"]
        todo(task=t).save()
        
        return redirect("index")
    return render(request,"add-task.html")      
    
def editTask(request,task_id):
    a=ToDo.objects.get(id=task_id)
    if request.method=="POST":
        t=request.POST["tk"]
        status=request.POST.get("status",False)
        a.task=t
        task.is_completed=status
        task.save()
        return redirect("index")
    return render(request,"edit-task.html",{"todo":task})

def deleteTask(request,task_id):
    task=todo.objects.get(id=task_id)
    task.delete()
    return redirect("index")