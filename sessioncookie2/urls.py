"""
URL configuration for sessioncookie2 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from appcookie2.views import homeview,addview,viewresults,updateview,deleteview

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home',homeview.as_view()),
    path('add/',addview.as_view()),
    path('view/',viewresults.as_view()),
    path('update/',updateview.as_view()),
    path('delete/',deleteview.as_view())
]
