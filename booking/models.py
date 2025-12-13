from django.db import models
from project_settings.base_model import BaseModel
# Create your models here.

class BookingRequest(BaseModel):
    room_uuids = models.JSONField(default=list, blank=True)
    hotel_uuid = models.ForeignKey("hotel.Hotel", on_delete=models.CASCADE)
    customer_uuid = models.ForeignKey("core.User", on_delete=models.CASCADE)
    total_expence = models.FloatField(default=0.0)
    customer_offering = models.FloatField(default=0.0)
    customer_note = models.TextField()
    requested_time = models.JSONField(default=dict)



class Booking(BaseModel):
    room_uuid = models.ForeignKey("hotel.Room", on_delete=models.CASCADE)
    hotel_uuid = models.ForeignKey("hotel.Hotel", on_delete=models.CASCADE)
    customer_uuid = models.ForeignKey("core.User", on_delete=models.CASCADE)
    booked_time = models.JSONField(default=dict)
    room_expence = models.FloatField(default=0.0)
    customer_offering = models.FloatField(default=0.0)
    customer_note = models.TextField()
    advanced = models.FloatField(default=0.0)
    paid = models.FloatField(default=0.0)
    pending = models.FloatField(default=0.0)
    is_fully_paid = models.BooleanField(default=True)
