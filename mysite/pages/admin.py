from django.contrib import admin

# pages/admin.py

from django.contrib import admin
from .models import Project # 1. Adım: Modelimizi import ediyoruz

# Register your models here.
admin.site.register(Project) # 2. Adım: Modelimizi kaydediyoruz