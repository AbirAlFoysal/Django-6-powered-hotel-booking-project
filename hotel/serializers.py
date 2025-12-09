from rest_framework import serializers
from .models import Hotel



class HotelUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = ('uuid', 'name', 'address', 'votes')
        read_only_fields = ('uuid', 'votes')

class HotelCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = ('uuid', 'name', 'address', 'votes')
        read_only_fields = ('uuid', 'votes')

    def validate_name(self, value):
        if Hotel.objects.filter(name__iexact=value).exists():
            raise serializers.ValidationError(f'Hotel named {value} already exists')
        return value

    def validate(self, data):
        address = data.get('address')
        if address is None or len(address) < 10:
            raise serializers.ValidationError('Address is too short, must be at least 10 characters long')
        return data

    def create(self, validated_data):
        return Hotel.objects.create(**validated_data)
    


class HotelListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = '__all__'
        read_only_fields = ('uuid', 'name', 'address', 'votes')