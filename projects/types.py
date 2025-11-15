import graphene
from graphene_django import DjangoObjectType
from .models import Project, Task

class ProjectType(DjangoObjectType):
    class Meta:
        model = Project
        fields = "__all__"

class TaskType(DjangoObjectType):
    class Meta:
        model = Task
        fields = "__all__"