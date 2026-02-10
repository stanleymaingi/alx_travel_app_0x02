# listings/urls.py
from django.urls import path
from .views import (
    ListingListAPIView,
    ListingDetailAPIView,
    BookingListCreateAPIView,
    ReviewListCreateAPIView,
    InitiatePaymentAPIView,
    VerifyPaymentAPIView,
)

urlpatterns = [
    # Listings
    path("listings/", ListingListAPIView.as_view(), name="listings"),
    path("listings/<int:pk>/", ListingDetailAPIView.as_view(), name="listing-detail"),

    # Bookings
    path("bookings/", BookingListCreateAPIView.as_view(), name="bookings"),

    # Reviews
    path("reviews/", ReviewListCreateAPIView.as_view(), name="reviews"),

    # Payments
    path("payments/initiate/", InitiatePaymentAPIView.as_view(), name="initiate-payment"),
    path("payments/verify/", VerifyPaymentAPIView.as_view(), name="verify-payment"),
]
