from rest_framework import generics, filters
from .models import Hotel
from .serializers import HotelCreateSerializer, HotelListSerializer, HotelUpdateSerializer
from project_settings.global_pagination import GlobalLimitOffsetPagination
from django_filters.rest_framework import DjangoFilterBackend


class HotelCreateListView(generics.ListCreateAPIView):
    pagination_class = GlobalLimitOffsetPagination
    queryset = Hotel.objects.all()
    serializer_class = HotelCreateSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    ordering_fields = ['created_at', 'updated_at', 'name', 'address']
    ordering = ['-created_at']
    filterset_fields = ['name', 'address']
    search_fields = ['name', 'address']

    # print(self.request.query_params)

    def get_serializer_class(self):
        list = self.request.query_params.get('detailed')
        if list=='true':
            return HotelListSerializer
        return self.serializer_class

    def get_queryset(self):
        return super().get_queryset() 
    


class HotelRetriveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelUpdateSerializer
    lookup_field = 'uuid'
    lookup_url_kwarg = 'hotel_uuid'

    