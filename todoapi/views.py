from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from todoapi.serializers import ToDoserializer
from myapp.models import todo

# Create your views here.
@api_view['GET','POST']
def allTasks(request):
    if request.method=="GET":
        tasks=todo.objects.all()
        serializer=ToDoserializer(tasks,many=True)
        return Response(serializer.data)
