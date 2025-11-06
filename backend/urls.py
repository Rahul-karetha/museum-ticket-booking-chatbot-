from django.contrib import admin
from django.urls import path, include
from backend.booking import views
from backend.booking.views import homepage, login_view, register_view, logout_view, register_admin, book_ticket # ✅ Make sure this import is present

urlpatterns = [
    path('', login_view, name='login'),  # 👈 root URL now loads login page
    path('home/', homepage, name='home'),
    path('register/', register_view, name='register'),
    path('register_admin/', views.register_admin, name='register_admin'),
    path('logout/', logout_view, name='logout'),
    path("explore/", views.explore, name="explore"),
    path("clear-tickets/", views.clear_user_tickets, name="clear_user_tickets"),

    path("museum/<str:museum_id>/", views.museum_detail, name="museum_detail"),
    path("your-tickets/", views.your_tickets, name="your_tickets"),
    path("book/<int:event_id>/", views.book_ticket, name="book_ticket"),
    # path('', homepage),                      # Homepage view
    path('admin/', admin.site.urls),         # Django admin
    path('api/', include('backend.booking.urls')),   # API endpoints like /api/chatbot/
]
