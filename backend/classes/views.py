from rest_framework import viewsets

from .models import ClassStream
from .serializers import ClassStreamSerializer


class ClassStreamViewSet(
    viewsets.ModelViewSet
):

    queryset = ClassStream.objects.all()

    serializer_class = (
        ClassStreamSerializer
    )