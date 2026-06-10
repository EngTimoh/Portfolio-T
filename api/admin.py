from django.contrib import admin
from api.models import myprofile, projects, message

# Register your models here.
admin.site.register(myprofile)
admin.site.register(projects)
admin.site.register(message)
