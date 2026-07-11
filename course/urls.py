from django.urls import path

from course.views import create_course, kir, royhat, det_course, delete_course, update_course

urlpatterns = [
    path('create', create_course, name='create_course'),
    path('kir', kir , name='kirish' ),
    path('royhat' , royhat , name='royhat' ),
    path('det/<int:id>',det_course , name = 'det_course' ),
    path('del/<int:id>', delete_course , name = 'ochirish'),
    path("upda/<int:id>" , update_course , name = "update")
]