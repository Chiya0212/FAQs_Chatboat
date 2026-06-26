from django.contrib import admin

from .models import FAQ, Topic


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at")
    search_fields = ("name", "description")


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ("question", "topic", "updated_at")
    list_filter = ("topic",)
    search_fields = ("question", "answer")
