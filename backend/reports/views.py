from rest_framework.views import APIView
from rest_framework.response import Response

from students.models import Student
from subjects.models import Subject
from classes.models import ClassStream


class DashboardAPIView(APIView):

    def get(self, request):

        return Response({

            "students":
                Student.objects.count(),

            "subjects":
                Subject.objects.count(),

            "streams":
                ClassStream.objects.count()

        })