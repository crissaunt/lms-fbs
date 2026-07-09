from django.db import models

# Create your models here.
class Airport(models.Model):
    code = models.CharField(primary_key=True, max_length=100)
    name = models.CharField(max_length=100, default="")
    city = models.CharField(max_length=100, unique=True)
    country = models.CharField(max_length=100 )

class Airline(models.Model):
    name = models.CharField(unique=True, max_length=100)
    code = models.CharField(unique=True, max_length=100  )

class Flight(models.Model):
    class Status(models.TextChoices):
        SCHEDULED = "scheduled", "Scheduled"
        BOARDING = "boarding", "Boarding"
        DEPARTED = "departed", "Departed"
        DELAYED = "delayed", "Delayed"
        ARRIVED = "arrived", "Arrived"
        CANCELLED = "cancelled", "Cancelled"


    flight_number = models.CharField(unique=True, max_length=100)
    airline = models.ForeignKey(Airline, related_name="flight", on_delete=models.CASCADE)
    origin = models.ForeignKey(Airport, related_name="origin_flights", on_delete=models.CASCADE)
    destination = models.ForeignKey(Airport, related_name="destination_flights", on_delete=models.CASCADE)
    departure_time = models.DateTimeField()
    arrival_time = models.DateTimeField()
    aircraft_Type = models.CharField(max_length=100)
    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.SCHEDULED)

class Seat(models.Model):
    class SeatClass(models.TextChoices):
        ECONOMY = "economy", "Economy"
        BUSINESS = "business", "Business"
        FIRST = "first", "First"

    flight = models.ForeignKey(Flight, related_name="flight_seat", on_delete=models.CASCADE)
    seat_number = models.CharField(max_length=20, unique=True)
    seat_class = models.CharField(max_length=50, choices=SeatClass.choices)
    is_available = models.BooleanField(default=True)
    price_modifier = models.DecimalField(max_digits=10, decimal_places=2)

class Booking(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        CONFIRMED = "confirmed", "Confirmed"
        CANCELLED = "cancelled", "Cancelled"
        COMPLETE = "Completed", "Completed"

    user = models.ForeignKey("auth.user", related_name="booking", on_delete=models.CASCADE)
    flight = models.ForeignKey(Flight, related_name="flight_booking", on_delete=models.CASCADE)
    seat = models.ForeignKey(Seat, related_name="seat_flight", on_delete=models.CASCADE)
    booking_reference = models.CharField(max_length=100, unique=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING )
    booked_at = models.DateTimeField(auto_now_add=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)

class Passenger(models.Model):
    booking = models.ForeignKey(Booking, related_name="passenger", on_delete=models.CASCADE)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)    
    middle_name = models.CharField(max_length=30)    
    passport_number = models.CharField(max_length=50)
    date_of_birth = models.DateTimeField()

class Payment(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        CONFIRMED = "confirmed", "Confirmed"
        REFUNDED = "refunded", "Refunded"
        FAILED = "failed", "Failed"

    booking = models.OneToOneField(Booking, related_name="payment", on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING) 
    method = models.CharField(max_length=50)   
    paid_at = models.DateTimeField(auto_now_add=True)