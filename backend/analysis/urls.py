from django.urls import path
from . import views

urlpatterns = [
    path('upload/', views.process_uploaded_file, name = 'upload_file'),
]
