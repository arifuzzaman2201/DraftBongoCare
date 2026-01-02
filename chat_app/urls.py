from django.urls import path
from .views import chat_page, chat_api

urlpatterns = [
    path("", chat_page),
    path("api/chat/", chat_api),
]
