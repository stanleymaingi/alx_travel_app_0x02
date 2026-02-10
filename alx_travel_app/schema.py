import graphene

# Simple GraphQL query
class Query(graphene.ObjectType):
    hello = graphene.String(default_value="Hello, ALX Travel!")

# This is the object Django is trying to import
schema = graphene.Schema(query=Query)
