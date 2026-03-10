from rest_framework import serializers
from flightsapp.models import FlightDetails

class FlightDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = FlightDetails
        fields = '__all__'