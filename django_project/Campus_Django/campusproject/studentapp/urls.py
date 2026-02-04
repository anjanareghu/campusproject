from django.urls import path
from . import views
urlpatterns = [
    path("list/",views.student_list),
]
#syntax - path('route','view')