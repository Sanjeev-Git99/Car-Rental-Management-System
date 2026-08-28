from django.contrib import admin
from .models import car, Bookcar, allotcar, profile

# Register models to the Django Admin Site
admin.site.register(car)
admin.site.register(Bookcar)
admin.site.register(allotcar)
admin.site.register(profile)
