"""
URL configuration for core project.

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
from django.urls import include, path
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token # استيراد دالة الدخول
from hooks.views import generate_hook_api, register_api # استيراد دالة التسجيل
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('hooks.urls')),
    path('api/login/', obtain_auth_token),# هذا الرابط سيستقبل الاسم وكلمة المرور ويعيد توكن
    path('api/register/', register_api), # المسار الجديد لإنشاء الحساب!
]
