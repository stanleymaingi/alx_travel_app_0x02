# alx_travel_app/schema.py
import graphene
from listings.schema import Query as ListingsQuery

class Query(ListingsQuery, graphene.ObjectType):
    # This allows combining multiple app queries in the future
    pass

schema = graphene.Schema(query=Query)
