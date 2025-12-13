from django.db import models
from project_settings.base_model import BaseModel
# Create your models here.


class NoticeType(models.TextChoices):
    REGULAR = "REGULAR", "Regular"
    WARNING = "WARNING", "Warning"
    EXPIRATION = "EXPIRATION", "Expiration"
    ACCEPTED = "ACCEPTED", "Accepted"
    ALERT = "ALERT", "Alert"        


class Notice(BaseModel):
    title = models.CharField(max_length=256)
    detail = models.TextField()
    notice_type = models.CharField(max_length=50, choices=NoticeType, default=NoticeType.REGULAR)
    expire_date = models.DateField(auto_now=False)
    notice_to_hotel = models.OneToOneField("hotel.Hotel",on_delete=models.CASCADE, blank=True, null=True)
    notice_to_user = models.OneToOneField("core.User",on_delete=models.CASCADE, blank=True, null=True)
    # notice_to_group = models.OneToOneField("core.User",on_delete=models.CASCADE, blank=True, null=True)