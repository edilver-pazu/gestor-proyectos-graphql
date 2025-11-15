import graphene
from .models import Project, Task
from .types import ProjectType, TaskType

class Query(graphene.ObjectType):
    all_projects = graphene.List(ProjectType)
    project_by_id = graphene.Field(ProjectType, id=graphene.Int())

    all_tasks = graphene.List(TaskType)
    task_by_id = graphene.Field(TaskType, id=graphene.Int())

    def resolve_all_projects(root, info):
        return Project.objects.all()

    def resolve_project_by_id(root, info, id):
        return Project.objects.get(pk=id)

    def resolve_all_tasks(root, info):
        return Task.objects.all()

    def resolve_task_by_id(root, info, id):
        return Task.objects.get(pk=id)