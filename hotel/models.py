from django.db import models
from project_settings.base_model import BaseModel
# Create your models here.


class Hotel(BaseModel):
    name = models.CharField(max_length=255)
    address = models.TextField()
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.name