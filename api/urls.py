from django.urls import path
from . import views

urlpatterns = [
    path('departments/', views.DepartmentListView.as_view()),
    path('departments/<int:pk>/', views.DepartmentDetailView.as_view()),
    path('departments/<int:pk>/teachers/', views.DepartmentTeachersView.as_view()),

    path('teachers/', views.TeacherListView.as_view()),
    path('teachers/<int:pk>/', views.TeacherDetailView.as_view()),
    path('teachers/<int:pk>/courses/', views.TeacherCoursesView.as_view()),

    path('students/', views.StudentListView.as_view()),
    path('students/<int:pk>/', views.StudentDetailView.as_view()),
    path('students/<int:pk>/courses/', views.StudentCoursesView.as_view()),

    path('courses/', views.CourseListView.as_view()),
    path('courses/<int:pk>/', views.CourseDetailView.as_view()),
    path('courses/<int:pk>/students/', views.CourseStudentsView.as_view()),

    path('enrollments/', views.EnrollmentListView.as_view()),
    path('enrollments/<int:pk>/', views.EnrollmentDetailView.as_view()),
]
