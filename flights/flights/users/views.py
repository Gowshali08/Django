from django.shortcuts import render
from rest_framework.views import APIView
from users.models import Status 
from users.serializer import StatusSerializer
from rest_framework.response import Response

# Create your views here.

class ALLStatusListView(APIView):
    def get(self,request,*args,**kwargs):
        qs = Status.objects.all()
        serializer = StatusSerializer(qs,many=True)
        return Response(serializer.data)