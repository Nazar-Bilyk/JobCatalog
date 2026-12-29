from django.contrib import admin
from .models import Vacancy


@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'company',
        'city',
        'category',
        'salary',
        'created_at'
    )

    list_filter = ('category', 'city')

    search_fields = (
        'title',
        'company',
        'description'
    )