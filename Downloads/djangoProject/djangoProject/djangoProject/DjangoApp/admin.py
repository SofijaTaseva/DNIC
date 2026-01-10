from django.contrib import admin
from .models import *

# Register your models here.


class ChefAdmin(admin.ModelAdmin):
    exclude = ['user']

    # Only superadmin can add new chefs
    def has_add_permission(self, request):
        if request.user.is_superuser:
            return True
        return False


class ApprenticeAdmin(admin.ModelAdmin):

    # Only superadmin can add new apprentices
    def has_add_permission(self, request):
        if request.user.is_superuser:
            return True
        return False

    # Only superadmin can change apprentices
    def has_change_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        return False


class CookingClassAdmin(admin.ModelAdmin):
    # Chefs can add cooking classes
    # and are automatically assigned as chef of newly created classes
    pass


class EnrollmentAdmin(admin.ModelAdmin):
    # Apprentices can only see the classes they are enrolled in
    pass


admin.site.register(Chef, ChefAdmin)
admin.site.register(CookingClass, CookingClassAdmin)
admin.site.register(Apprentice, ApprenticeAdmin)
admin.site.register(Enrollment, EnrollmentAdmin)
