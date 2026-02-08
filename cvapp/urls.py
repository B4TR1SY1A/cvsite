
from django.urls import path 
from . import views 
 
urlpatterns = [ 
    path('', views.cv_home, name='cv_home'),       # Home page CV 
    path('pdf/', views.cv_pdf, name='cv_pdf'),     # PDF download 
]