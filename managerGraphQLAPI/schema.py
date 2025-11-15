import graphene
from projects.queries import Query as ProjectsQuery
from projects.mutations import Mutation as ProjectsMutation

class Query(ProjectsQuery, graphene.ObjectType):
    pass

class Mutation(ProjectsMutation, graphene.ObjectType):
    pass

schema = graphene.Schema(query=Query, mutation=Mutation)