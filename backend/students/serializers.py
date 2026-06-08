from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class_stream_name = serializers.CharField(source='class_stream.full_name', read_only=True)
    full_name = serializers.CharField(read_only=True)
    
    class Meta:
        model = Student
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')