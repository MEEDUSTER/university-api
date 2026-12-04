from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404

from .models import Department, Teacher, Student, Course, Enrollment
from .serializers import (
    DepartmentSerializer, TeacherSerializer, StudentSerializer,
    CourseSerializer, EnrollmentSerializer,
)


class BaseListView(APIView):
    model = None
    serializer_class = None

    def get_queryset(self):
        return self.model.objects.all()

    def get(self, request):
        serializer = self.serializer_class(self.get_queryset(), many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BaseDetailView(APIView):
    model = None
    serializer_class = None

    def get_object(self, pk):
        try:
            return self.model.objects.get(pk=pk)
        except self.model.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        obj = self.get_object(pk)
        return Response(self.serializer_class(obj).data)

    def put(self, request, pk):
        obj = self.get_object(pk)
        serializer = self.serializer_class(obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        obj = self.get_object(pk)
        serializer = self.serializer_class(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        obj = self.get_object(pk)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class DepartmentListView(BaseListView):
    model = Department
    serializer_class = DepartmentSerializer


class DepartmentDetailView(BaseDetailView):
    model = Department
    serializer_class = DepartmentSerializer


class TeacherListView(BaseListView):
    model = Teacher
    serializer_class = TeacherSerializer


class TeacherDetailView(BaseDetailView):
    model = Teacher
    serializer_class = TeacherSerializer


class StudentListView(BaseListView):
    model = Student
    serializer_class = StudentSerializer


class StudentDetailView(BaseDetailView):
    model = Student
    serializer_class = StudentSerializer


class CourseListView(BaseListView):
    model = Course
    serializer_class = CourseSerializer

    def get_queryset(self):
        queryset = self.model.objects.all()
        department = self.request.query_params.get('department')
        if department:
            queryset = queryset.filter(department=department)
        search = self.request.query_params.get('search')
        if search:
            queryset = queryset.filter(name__icontains=search)
        return queryset


class CourseDetailView(BaseDetailView):
    model = Course
    serializer_class = CourseSerializer


class EnrollmentListView(BaseListView):
    model = Enrollment
    serializer_class = EnrollmentSerializer


class EnrollmentDetailView(BaseDetailView):
    model = Enrollment
    serializer_class = EnrollmentSerializer


class StudentCoursesView(APIView):
    def get(self, request, pk):
        try:
            student = Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            raise Http404
        enrollments = student.enrollments.select_related('course')
        return Response(EnrollmentSerializer(enrollments, many=True).data)


class TeacherCoursesView(APIView):
    def get(self, request, pk):
        try:
            teacher = Teacher.objects.get(pk=pk)
        except Teacher.DoesNotExist:
            raise Http404
        return Response(CourseSerializer(teacher.courses.all(), many=True).data)


class DepartmentTeachersView(APIView):
    def get(self, request, pk):
        try:
            department = Department.objects.get(pk=pk)
        except Department.DoesNotExist:
            raise Http404
        return Response(TeacherSerializer(department.teachers.all(), many=True).data)


class CourseStudentsView(APIView):
    def get(self, request, pk):
        try:
            course = Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            raise Http404
        return Response(StudentSerializer(course.students.all(), many=True).data)
