import requests
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics

from .models import Listing, Booking, Review, Payment
from .serializers import ListingSerializer, BookingSerializer, ReviewSerializer
from .tasks import send_payment_confirmation_email

# ---------------------------
# Listings
# ---------------------------
class ListingListAPIView(generics.ListCreateAPIView):
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer

class ListingDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer

# ---------------------------
# Bookings
# ---------------------------
class BookingListCreateAPIView(generics.ListCreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

    def perform_create(self, serializer):
        booking = serializer.save(guest=self.request.user)
        # Automatically initiate payment after booking creation
        InitiatePaymentAPIView.initiate_payment_for_booking(booking)

# ---------------------------
# Reviews
# ---------------------------
class ReviewListCreateAPIView(generics.ListCreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

# ---------------------------
# Payment Views
# ---------------------------
class InitiatePaymentAPIView(APIView):

    @staticmethod
    def initiate_payment_for_booking(booking):
        chapa_url = "https://api.chapa.co/v1/transaction/initialize"
        headers = {"Authorization": f"Bearer {settings.CHAPA_SECRET_KEY}"}
        data = {
            "amount": float(booking.total_price),
            "currency": "ETB",
            "tx_ref": str(booking.id),
            "callback_url": "http://localhost:8000/payments/verify/",
            "email": booking.guest.email,
        }

        response = requests.post(chapa_url, json=data, headers=headers)
        if response.status_code == 200:
            payment_data = response.json()["data"]
            Payment.objects.create(
                booking=booking,
                transaction_id=payment_data["id"],
                status="Pending",
                amount=booking.total_price
            )
            return payment_data["checkout_url"]
        else:
            Payment.objects.create(
                booking=booking,
                status="Failed",
                amount=booking.total_price
            )
            return None

    def post(self, request):
        booking_id = request.data.get("booking_id")
        try:
            booking = Booking.objects.get(id=booking_id)
        except Booking.DoesNotExist:
            return Response({"error": "Booking not found"}, status=status.HTTP_404_NOT_FOUND)

        payment_url = self.initiate_payment_for_booking(booking)
        if payment_url:
            return Response({"payment_url": payment_url})
        return Response({"error": "Payment initiation failed"}, status=status.HTTP_400_BAD_REQUEST)

class VerifyPaymentAPIView(APIView):
    def get(self, request):
        tx_ref = request.GET.get("tx_ref")
        try:
            booking = Booking.objects.get(id=tx_ref)
            payment = booking.payment
        except (Booking.DoesNotExist, Payment.DoesNotExist):
            return Response({"error": "Payment not found"}, status=status.HTTP_404_NOT_FOUND)

        chapa_url = f"https://api.chapa.co/v1/transaction/verify/{payment.transaction_id}"
        headers = {"Authorization": f"Bearer {settings.CHAPA_SECRET_KEY}"}
        response = requests.get(chapa_url, headers=headers)

        if response.status_code == 200 and response.json()["data"]["status"] == "success":
            payment.status = "Completed"
            payment.save()
            send_payment_confirmation_email.delay(booking.guest.email, booking.id)
            return Response({"status": "Payment completed"})
        else:
            payment.status = "Failed"
            payment.save()
            return Response({"status": "Payment failed"})
