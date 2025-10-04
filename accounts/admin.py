from django.contrib import admin
from .models import details
# Register your models here.
class classadmin(admin.ModelAdmin):
    list_display=("name","sex","roll_number")
admin.site.register(details,classadmin)