from django.db import models

# Create your models here.


class Course(models.Model):
    COURSE_CHOICES = (
        ('diniy' , 'Diniy'),
        ('dunyoviy' , 'Dunyoviy'),
    )
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True , null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.IntegerField()
    course_teacher_name = models.CharField(max_length=100)
    category = models.CharField(max_length=100 , choices=COURSE_CHOICES)

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'course'
        ordering = ['-pk']
        verbose_name = 'course'
        verbose_name_plural = 'courses'
