from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Project, Feedback

# Custom User Admin
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Fields', {'fields': ('role',)}),
    )
    list_display = ['username', 'email', 'first_name', 'last_name', 'role', 'is_staff']

admin.site.register(User, CustomUserAdmin)

# Feedback Admin
@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('id', 'project', 'reviewer', 'given_at', 'is_approved')
    list_filter = ('given_at', 'is_approved')
    search_fields = ('project__title', 'reviewer__username', 'comments')

# Project Admin
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'student', 'status', 'abstract')
    list_filter = ['status']
    search_fields = ['title', 'tech_stack']
    ordering = ['-created_at']  # This ensures newest projects appear at top in admin
