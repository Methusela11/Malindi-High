from rest_framework import serializers
from .models import ClassStream


class ClassStreamSerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = ClassStream
        fields = '__all__'