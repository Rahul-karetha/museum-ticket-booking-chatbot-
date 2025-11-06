from django.urls import path

from . import views
from .views import (
    chatbot_view,
    login_view,
    register_view,
    logout_view,
    homepage,
    explore,
    your_tickets,
    book_ticket,
)

urlpatterns = [
    path('chatbot/', chatbot_view, name='chatbot'),
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('logout/', logout_view, name='logout'),
    path("explore/", views.explore, name="explore"),
    path("clear-tickets/", views.clear_user_tickets, name="clear_user_tickets"),

    path("your_tickets/", views.your_tickets, name='your_tickets'),
    path("book-event/<str:event_id>/", views.book_ticket, name="book_ticket"),
    path('home/', homepage, name='home'),  # optional: accessible as /api/home/ if included here
]
