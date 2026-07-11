from django.forms import ModelForm
from course.models import Course

class CourseForm(ModelForm):
    class Meta:
        model = Course        # Course classi ichida forma yaratadi
        fields = '__all__'    # Modeldagi barcha fieldlarni formaga qo'shadi
