from django.shortcuts import render
from flightsapp.models import FlightDetails
from flightsapp.serializer import FlightDetailsSerializer
from django.http import JsonResponse
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
@csrf_exempt
def FlightAPIViews(request):
    if request.method == 'GET':
        flights=FlightDetails.objects.all()
        flight_data=FlightDetailsSerializer(flights,many =True)
        return JsonResponse(flight_data.data,safe=False)
    elif request.method =='POST':
        flights=JSONParser().parse(request)
        flight_serializer=FlightDetailsSerializer(data=flights)
        if flight_serializer.is_valid():
            flight_serializer.save()
        return JsonResponse("added successfully",safe=False)
    elif request.method =='PUT':
        flights=JSONParser().parse(request)
        old_record=FlightDetails.objects.get(id=flights)
        flight_serializer=FlightDetailsSerializer(old_record,data=flights)
        if flight_serializer.is_valid():
            flight_serializer.save()
        return JsonResponse("record updated successfully",safe=False)
    elif request.method=='DELETE':
        flight_data=FlightDetails.objects.get(id=id)
        flight_data.delete()
        return JsonResponse("deleted succesfullly",safe=False)