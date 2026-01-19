from django.urls import path
from . import views

urlpatterns = [
    path('main/',views.home, name="Home"),
    path('<int:id>/',views.post,name = 'post'),
   
    
   
]
