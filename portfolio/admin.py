from django.contrib import admin
from .models import Project, SkillCategory, Experience, Certification, ContactMessage


# Register your models here.
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "status", "order")
    list_editable = ("status", "order")


admin.site.register(SkillCategory)
admin.site.register(Experience)
admin.site.register(Certification)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
