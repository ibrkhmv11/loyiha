from django.contrib import admin

from course.models import Course

# Register your models here.
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'price']
    search_fields = ['title', 'description']
    list_filter = ['title', 'description']


