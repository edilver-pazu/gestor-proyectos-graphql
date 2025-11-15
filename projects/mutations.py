import graphene
from .models import Project, Task
from .types import ProjectType, TaskType

# Crear Proyecto
class CreateProject(graphene.Mutation):
    class Arguments:
        name = graphene.String(required=True)
        description = graphene.String(required=True)

    project = graphene.Field(ProjectType)

    def mutate(self, info, name, description):
        project = Project(name=name, description=description)
        project.save()
        return CreateProject(project=project)


# Crear Tarea
class CreateTask(graphene.Mutation):
    class Arguments:
        project_id = graphene.Int(required=True)
        title = graphene.String(required=True)

    task = graphene.Field(TaskType)

    def mutate(self, info, project_id, title):
        task = Task(project_id=project_id, title=title)
        task.save()
        return CreateTask(task=task)


# Actualizar tarea
class ToggleTask(graphene.Mutation):
    class Arguments:
        id = graphene.Int(required=True)

    task = graphene.Field(TaskType)

    def mutate(self, info, id):
        task = Task.objects.get(pk=id)
        task.completed = not task.completed
        task.save()
        return ToggleTask(task=task)


class Mutation(graphene.ObjectType):
    create_project = CreateProject.Field()
    create_task = CreateTask.Field()
    toggle_task = ToggleTask.Field()