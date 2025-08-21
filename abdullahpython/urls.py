"""
URL configuration for abdullahpython project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from abdullahpython import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', views.print_hello),
    path('about/', views.about),
    path('info/', views.info),
    path('signin/', views.signin, name="signin"),
    path('dashboard/', views.dashboard, name="dashboard"),
    path('blank/', views.blnk, name="blnk"),
    path('buttons/', views.btns, name="btns"),
    path('cards/', views.crds, name="crds"),
    path('charts/', views.chrts, name="chrts"),
    path('forgot-password/', views.forgotpass, name="forgotpass"),
    path('signup/', views.signup, name="signup"),
    path('tables/', views.tbls, name="tbls"),
    path('utilities-animation/', views.utilanim, name="utilanim"),
    path('utilities-border/', views.utilborder, name="utilborder"),
    path('utilities-color/', views.utilcolor, name="utilcolor"),
    path('utilities-other/', views.utilother, name="utilother"),
    path('404/', views.fourzerofour, name="fourzerofour"),
]