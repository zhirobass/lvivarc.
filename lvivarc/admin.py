from django.contrib import admin

from .models import ArcObj, ArcType

admin.site.register(ArcType)
admin.site.register(ArcObj)
