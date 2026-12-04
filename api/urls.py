from rest_framework.routers import DefaultRouter
from .views import (
    DepartmentViewSet, TeacherViewSet, StudentViewSet,
    CourseViewSet, EnrollmentViewSet,
)

router = DefaultRouter()
router.register('departments', DepartmentViewSet)
router.register('teachers', TeacherViewSet)
router.register('students', StudentViewSet)
router.register('courses', CourseViewSet)
router.register('enrollments', EnrollmentViewSet)

urlpatterns = router.urls
