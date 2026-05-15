from django.contrib import admin
from django.urls import path, include
from .views import *

urlpatterns = [
    path('', report_card, name='report_card'),
    path('add-marks/', add_marks),
    path('add-student/', add_student),
    path('add-subject/', add_subject),
    path('login/', teacher_login)
]
