from django.urls import path
from .views import ApplicationListCreateView, N8NWebhookView

urlpatterns = [
    path('applications/', ApplicationListCreateView.as_view(), name='applications'),
    path('webhook/n8n/', N8NWebhookView.as_view(), name='n8n-webhook'),
]
