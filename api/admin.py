from django.contrib import admin
from .models import Department, Teacher, Student, Course, Enrollment

admin.site.register([Department, Teacher, Student, Course, Enrollment])
