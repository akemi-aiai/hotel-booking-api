from django.db.models import Q
from bookings.models import Booking
from rooms.models import Room

def get_available_rooms(start_date, end_date):
    booked_rooms = Booking.objects.filter(
        Q(start_date__lt=end_date) &
        Q(end_date__gt=start_date)
    ).values_list('room_id', flat=True)

    return Room.objects.exclude(id__in=booked_rooms)
