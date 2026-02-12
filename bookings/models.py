from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models

from rooms.models import Room


class Booking(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="bookings")
    start_date = models.DateField()
    end_date = models.DateField()

    class Meta:
        ordering = ["-start_date"]
        indexes = [
            models.Index(fields=["room", "start_date", "end_date"]),
            models.Index(fields=["user", "start_date"]),
        ]

    def clean(self):
        # 1) Проверка диапазона дат
        if self.start_date and self.end_date and self.end_date <= self.start_date:
            raise ValidationError("Дата окончания должна быть позже даты начала.")

        # 2) Проверка пересечения броней
        # Правильное пересечение для полуинтервала [start_date, end_date):
        # конфликт, если existing_start < new_end AND existing_end > new_start
        if self.room_id and self.start_date and self.end_date:
            overlapping = (
                Booking.objects.filter(room_id=self.room_id)
                .exclude(pk=self.pk)
                .filter(start_date__lt=self.end_date, end_date__gt=self.start_date)
            )
            if overlapping.exists():
                raise ValidationError("Эта комната уже забронирована на выбранные даты.")

    def __str__(self) -> str:
        return f"{self.room} ({self.start_date} - {self.end_date})"
