from rest_framework import serializers
from .models import Project, Task, Note


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
fields = '__all__'


class ProjectSerializer(serializers.ModelSerializer):
    tasks = TaskSerializer(many=True, read_only=True)
class Meta:
    model = Project
fields = '__all__'


class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
fields = '__all__'