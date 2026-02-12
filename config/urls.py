from django.contrib import admin
from django.urls import path
from rest_framework.routers import DefaultRouter

from rooms.views import RoomViewSet
from bookings.views import BookingViewSet

router = DefaultRouter()
router.register(r"rooms", RoomViewSet, basename="room")
router.register(r"bookings", BookingViewSet, basename="booking")

urlpatterns = [
    path("admin/", admin.site.urls),
]

urlpatterns += router.urls
