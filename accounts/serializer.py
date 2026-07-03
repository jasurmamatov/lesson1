from rest_framework import serializers
from .models import Account


class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = "__all__"

    def validate_first_name(self, value):
        if len(value) < 3:
            raise serializers.ValidationError(
                "Ism kamida 3 ta belgidan iborat bo'lishi kerak."
            )
        return value

    def validate_last_name(self, value):
        if len(value) < 3:
            raise serializers.ValidationError(
                "Familiya kamida 3 ta belgidan iborat bo'lishi kerak."
            )
        return value

    def validate_phone(self, value):
        if not value.isdigit():
            raise serializers.ValidationError(
                "Telefon raqami faqat raqamlardan iborat bo'lishi kerak."
            )

        if len(value) != 12:
            raise serializers.ValidationError(
                "Telefon raqami 12 ta raqamdan iborat bo'lishi kerak."
            )

        return value

    def validate_email(self, value):
        if "@gmail.com" not in value:
            raise serializers.ValidationError(
                "Faqat gmail manzili qabul qilinadi."
            )
        return value

    def validate_year(self, value):
        if value < 1900 or value > 2026:
            raise serializers.ValidationError(
                "Yil noto'g'ri kiritilgan."
            )
        return value