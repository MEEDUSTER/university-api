from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

from .models import Department, Teacher, Student, Course, Enrollment
from .serializers import (
    DepartmentSerializer, TeacherSerializer, StudentSerializer,
    CourseSerializer, EnrollmentSerializer,
)


class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

    @action(detail=True, methods=['get'])
    def teachers(self, request, pk=None):
        department = self.get_object()
        return Response(TeacherSerializer(department.teachers.all(), many=True).data)


class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

    @action(detail=True, methods=['get'])
    def courses(self, request, pk=None):
        teacher = self.get_object()
        return Response(CourseSerializer(teacher.courses.all(), many=True).data)


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    @action(detail=True, methods=['get'])
    def courses(self, request, pk=None):
        student = self.get_object()
        enrollments = student.enrollments.select_related('course')
        return Response(EnrollmentSerializer(enrollments, many=True).data)


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.select_related('teacher', 'department')
    serializer_class = CourseSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['department']
    search_fields = ['name']

    @action(detail=True, methods=['get'])
    def students(self, request, pk=None):
        course = self.get_object()
        return Response(StudentSerializer(course.students.all(), many=True).data)


class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.select_related('student', 'course')
    serializer_class = EnrollmentSerializer
