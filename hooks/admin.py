from django.contrib import admin

# Register your models hfrom django.contrib import admin
from .models import GeneratedHook

# هذا السطر يضيف جدولك للوحة التحكم
admin.site.register(GeneratedHook)
