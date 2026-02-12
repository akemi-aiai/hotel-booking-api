from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('room', 'user', 'start_date', 'end_date')
    list_filter = ('room', 'start_date', 'end_date')
    search_fields = ('user__username', 'room__name')

    def save_model(self, request, obj, form, change):
        obj.full_clean()  # вызывает clean()
        super().save_model(request, obj, form, change)
