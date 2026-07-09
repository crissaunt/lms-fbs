from django.contrib.auth.models import User
from rest_framework import serializers
from be.app.models import *

class AirportSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Airport
        fields = [
             "code","name","city","country"
        ]
class AirlineSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model= Airline
        fields =[
            "name", "code"
        ]   

class SeatSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Seat
        fields =[
            "flight", "seat_number", "seat_class", "price_modifier" , "is_available"
        ]

class FlightSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Flight
        fields = [
            "flight_number", "airline", "origin", "destination", 
            "departure_time", "arrival_time", "base_price", "status"
        ] 

class PassengerSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Passenger
        fields = [
            "booking", "first_name", "middle_name", "last_name" , 
            "passport_number", "date_of_birth"
        ]

class PaymentSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Payment
        fields = [
            "booking", "amount", "status" , "method" , "paid_at"
        ]

class BookingSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Booking
        fields = [
            "user", "flight", "seat", "booking_reference", "status", "booked_at", "total_price"
        ]