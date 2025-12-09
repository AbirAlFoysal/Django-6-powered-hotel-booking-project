from django.urls import path
from .views import (
    HotelCreateListView, HotelRetriveUpdateDeleteView
)


urlpatterns = [
    path('', HotelCreateListView.as_view(), name='hotel-create-list'),
    path('<str:hotel_uuid>/', HotelRetriveUpdateDeleteView.as_view(), name='hotel-retrieve-update-delete'),
]
