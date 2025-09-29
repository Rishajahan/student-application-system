from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Application
from .serializers import ApplicationSerializer
import requests

# Replace this with your actual n8n webhook URL
N8N_WEBHOOK_URL = " https://debbi-primogenital-superperfectly.ngrok-free.dev/webhook/student_application"

class ApplicationListCreateView(generics.ListCreateAPIView):
    queryset = Application.objects.all()
    serializer_class = ApplicationSerializer

    def perform_create(self, serializer):
        application = serializer.save()
        # Send data to n8n webhook
        try:
            requests.post(N8N_WEBHOOK_URL, json=serializer.data)
        except Exception as e:
            print("Failed to send data to n8n:", e)

class N8NWebhookView(APIView):
    def post(self, request):
        # Echo data back for testing webhook
        return Response({"received": request.data})
