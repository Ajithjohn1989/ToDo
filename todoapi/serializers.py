from rest_framework import serializers
from .models import tasks
class ToDoserializer(serializers.ModelSerializer):
    class Meta:
        model=Tasks
        fields=["id","task" ]