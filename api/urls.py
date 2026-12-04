from django.urls import path
from .views import (
    DepartmentListView, DepartmentDetailView, DepartmentTeachersView,
    TeacherListView, TeacherDetailView, TeacherCoursesView,
    StudentListView, StudentDetailView, StudentCoursesView,
    CourseListView, CourseDetailView, CourseStudentsView,
    EnrollmentListView, EnrollmentDetailView,
)

urlpatterns = [
    path('departments/', DepartmentListView.as_view()),
    path('departments/<int:pk>/', DepartmentDetailView.as_view()),
    path('departments/<int:pk>/teachers/', DepartmentTeachersView.as_view()),
    path('teachers/', TeacherListView.as_view()),
    path('teachers/<int:pk>/', TeacherDetailView.as_view()),
    path('teachers/<int:pk>/courses/', TeacherCoursesView.as_view()),
    path('students/', StudentListView.as_view()),
    path('students/<int:pk>/', StudentDetailView.as_view()),
    path('students/<int:pk>/courses/', StudentCoursesView.as_view()),
    path('courses/', CourseListView.as_view()),
    path('courses/<int:pk>/', CourseDetailView.as_view()),
    path('courses/<int:pk>/students/', CourseStudentsView.as_view()),
    path('enrollments/', EnrollmentListView.as_view()),
    path('enrollments/<int:pk>/', EnrollmentDetailView.as_view()),
]
