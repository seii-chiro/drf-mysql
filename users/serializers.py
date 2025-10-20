from rest_framework import serializers
from .models import CustomUser


class UserSerializer(serializers.ModelSerializer):
    user = serializers.SerializerMethodField()

    class Meta:
        model = CustomUser
        fields = ["id", "user", "username", "first_name", "last_name"]

    def get_user(self, obj):
        return str(obj)
