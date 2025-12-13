from django.db import models
from project_settings.base_model import BaseModel
# Create your models here.

from django.db import models



class Hotel(BaseModel):
    name = models.CharField(max_length=255)
    base_line = models.CharField(max_length=255, null=True, blank=True)
    title = models.CharField(max_length=255)
    address = models.TextField()
    description = models.TextField(blank=True, null=True)
    rating = models.FloatField(default=0.0)
    viewer_count = models.FloatField(default=0.0)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name='hotels', null=True, blank=True)
    employees = models.ManyToManyField("core.User", related_name='hotels', blank=True)
    hotel_amenitys = models.JSONField(
        default=lambda: ["wifi","parking","pool","gym","spa","restaurant","bar","laundry","conference_room","parking_service"],
        blank=True
    )
    room_amenitys = models.JSONField(
        default=lambda: ["wifi","ac","tv","safe","balcony","sea_view","mountain_view","room_service"],
        blank=True
    )
    images = models.JSONField(default=list, blank=True)

    def __str__(self):
        return self.name
    

class RoomType(models.TextChoices):
    REGULAR = "REGULAR", "Regular"
    STANDARD = "STANDARD", "Standard"
    SINGLE = "SINGLE", "Single"
    DOUBLE = "DOUBLE", "Double"
    TRIPLE = "TRIPLE", "Triple"
    QUAD = "QUAD", "Quad"
    FAMILY = "FAMILY", "Family"
    DELUXE = "DELUXE", "Deluxe"
    PREMIUM = "PREMIUM", "Premium"
    BUSINESS = "BUSINESS", "Business"
    SUITE = "SUITE", "Suite"
    FREE_SIZE = "FREE_SIZE", "Free Size"


class Room(BaseModel):
    name = models.CharField(max_length=128)
    room_number = models.CharField(max_length=20)
    rate = models.FloatField(default=0.0)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='rooms')
    room_type = models.CharField(max_length=20, choices=RoomType.choices, default=RoomType.REGULAR)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    capacity = models.IntegerField(default=1)
    beds = models.IntegerField(default=1)
    washrooms = models.IntegerField(default=1)
    balcony = models.IntegerField(default=0)
    amenities = models.JSONField(default=list, blank=True)
    description = models.TextField(blank=True, null=True)
    images = models.JSONField(default=list, blank=True)
    is_available = models.BooleanField(default=True)
    is_negotiable = models.BooleanField(default=False)
    rating = models.FloatField(default=0.0)

    def __str__(self):
        return f'{self.name} - {self.hotel.name}'

class Review(BaseModel):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='reviews')
    room_uuid = models.ForeignKey(Room, on_delete=models.CASCADE, blank=True, null=True)
    booking_uuid = models.ForeignKey("booking.Booking", on_delete=models.CASCADE, blank=True, null=True)
    user = models.ForeignKey("core.User", on_delete=models.CASCADE, related_name='reviews')
    user_name = models.CharField(max_length=255)
    user_avatar = models.URLField(null=True, blank=True)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)], default=5)
    comment = models.TextField(blank=True, null=True)
    