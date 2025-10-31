from rest_framework import serializers
from .models import *

class BookAddSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = "__all__"

class BookSearchSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=20)