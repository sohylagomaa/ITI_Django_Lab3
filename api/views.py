from rest_framework import viewsets
from .models import Teacher, Course, Student
from .serializers import TeacherSerializer, CourseSerializer, StudentSerializer

class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

class StudentViewSet(viewsets.ModelViewSet):
    serializer_class = StudentSerializer

    def get_queryset(self):
        queryset = Student.objects.all()
        level_param = self.request.query_params.get('level')
        gender_param = self.request.query_params.get('gender')

        if level_param:
            queryset = queryset.filter(level__iexact=level_param)
        if gender_param:
            queryset = queryset.filter(gender__iexact=gender_param)
            
        return queryset