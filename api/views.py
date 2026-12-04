from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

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
        return get_object_or_404(self.model, pk=pk)

    def get(self, request, pk):
        serializer = self.serializer_class(self.get_object(pk))
        return Response(serializer.data)

    def put(self, request, pk):
        serializer = self.serializer_class(self.get_object(pk), data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        serializer = self.serializer_class(self.get_object(pk), data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        self.get_object(pk).delete()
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
        courses = Course.objects.select_related('teacher', 'department')
        department = self.request.query_params.get('department')
        search = self.request.query_params.get('search')
        if department:
            courses = courses.filter(department_id=department)
        if search:
            courses = courses.filter(name__icontains=search)
        return courses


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
        student = get_object_or_404(Student, pk=pk)
        enrollments = student.enrollments.select_related('course')
        return Response(EnrollmentSerializer(enrollments, many=True).data)


class TeacherCoursesView(APIView):
    def get(self, request, pk):
        teacher = get_object_or_404(Teacher, pk=pk)
        return Response(CourseSerializer(teacher.courses.all(), many=True).data)


class DepartmentTeachersView(APIView):
    def get(self, request, pk):
        department = get_object_or_404(Department, pk=pk)
        return Response(TeacherSerializer(department.teachers.all(), many=True).data)


class CourseStudentsView(APIView):
    def get(self, request, pk):
        course = get_object_or_404(Course, pk=pk)
        return Response(StudentSerializer(course.students.all(), many=True).data)
