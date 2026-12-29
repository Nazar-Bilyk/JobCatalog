from django.db import models


class Vacancy(models.Model):
    CATEGORY_CHOICES = [
        ('IT', 'IT та програмування'),
        ('Sales', 'Продажі'),
        ('Logistics', 'Логістика'),
        ('Education', 'Освіта'),
        ('Production', 'Виробництво'),
        ('Other', 'Інше'),
    ]

    title = models.CharField(
        max_length=200,
        verbose_name='Назва вакансії'
    )

    company = models.CharField(
        max_length=200,
        verbose_name='Компанія'
    )

    city = models.CharField(
        max_length=100,
        default='Дніпро',
        verbose_name='Місто'
    )

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='Other',
        verbose_name='Категорія'
    )

    salary = models.CharField(
        max_length=100,
        verbose_name='Заробітна плата'
    )

    description = models.TextField(
        verbose_name='Опис вакансії'
    )

    requirements = models.TextField(
        verbose_name='Вимоги'
    )

    contact_email = models.EmailField(
        verbose_name='Email для зв’язку'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.title} — {self.company}'

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Вакансія'
        verbose_name_plural = 'Вакансії'