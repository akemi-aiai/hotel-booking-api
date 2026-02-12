from rest_framework import serializers
from .models import Booking


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ["id", "user", "room", "start_date", "end_date"]
        read_only_fields = ["id", "user"]

    def validate(self, attrs):
        # При partial update часть полей может отсутствовать — добираем из instance
        instance = getattr(self, "instance", None)

        start_date = attrs.get("start_date") or (instance.start_date if instance else None)
        end_date = attrs.get("end_date") or (instance.end_date if instance else None)
        room = attrs.get("room") or (instance.room if instance else None)

        if start_date and end_date and end_date <= start_date:
            raise serializers.ValidationError({"end_date": "Дата окончания должна быть позже даты начала."})

        if room and start_date and end_date:
            qs = Booking.objects.filter(room=room).filter(start_date__lt=end_date, end_date__gt=start_date)
            if instance:
                qs = qs.exclude(pk=instance.pk)
            if qs.exists():
                raise serializers.ValidationError("Эта комната уже забронирована на выбранные даты.")

        return attrs
