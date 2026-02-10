import graphene
from graphene_django import DjangoObjectType
from .models import Listing, Booking, Review

class ListingType(DjangoObjectType):
    class Meta:
        model = Listing
        fields = "__all__"

class BookingType(DjangoObjectType):
    class Meta:
        model = Booking
        fields = "__all__"

class ReviewType(DjangoObjectType):
    class Meta:
        model = Review
        fields = "__all__"

class Query(graphene.ObjectType):
    all_listings = graphene.List(ListingType)
    all_bookings = graphene.List(BookingType)
    all_reviews = graphene.List(ReviewType)

    def resolve_all_listings(root, info):
        return Listing.objects.all()

    def resolve_all_bookings(root, info):
        return Booking.objects.all()

    def resolve_all_reviews(root, info):
        return Review.objects.all()
