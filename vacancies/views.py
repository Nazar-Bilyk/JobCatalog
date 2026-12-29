
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib.admin.views.decorators import staff_member_required

from .models import Vacancy
from .forms import VacancyForm


def home(request):
    latest_vacancies = Vacancy.objects.all()[:6]

    context = {
        'latest_vacancies': latest_vacancies,
        'vacancy_count': Vacancy.objects.count(),
    }

    return render(request, 'vacancies/home.html', context)


def vacancy_list(request):
    vacancies = Vacancy.objects.all()

    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '')
    city = request.GET.get('city', '')

    if query:
        vacancies = vacancies.filter(
            Q(title__icontains=query) |
            Q(company__icontains=query) |
            Q(description__icontains=query)
        )

    if category:
        vacancies = vacancies.filter(category=category)

    if city:
        vacancies = vacancies.filter(city__icontains=city)

    context = {
        'vacancies': vacancies,
        'query': query,
        'selected_category': category,
        'selected_city': city,
        'categories': Vacancy.CATEGORY_CHOICES,
        'cities': Vacancy.objects.values_list(
            'city', flat=True
        ).distinct(),
    }

    return render(request, 'vacancies/vacancy_list.html', context)


def vacancy_detail(request, pk):
    vacancy = get_object_or_404(Vacancy, pk=pk)

    return render(
        request,
        'vacancies/vacancy_detail.html',
        {'vacancy': vacancy}
    )


@staff_member_required
def vacancy_create(request):
    if request.method == 'POST':
        form = VacancyForm(request.POST)

        if form.is_valid():
            vacancy = form.save()
            return redirect('vacancy_detail', pk=vacancy.pk)

    else:
        form = VacancyForm()

    return render(
        request,
        'vacancies/vacancy_form.html',
        {
            'form': form,
            'page_title': 'Додати вакансію'
        }
    )


@staff_member_required
def vacancy_update(request, pk):
    vacancy = get_object_or_404(Vacancy, pk=pk)

    if request.method == 'POST':
        form = VacancyForm(request.POST, instance=vacancy)

        if form.is_valid():
            form.save()
            return redirect('vacancy_detail', pk=vacancy.pk)

    else:
        form = VacancyForm(instance=vacancy)

    return render(
        request,
        'vacancies/vacancy_form.html',
        {
            'form': form,
            'page_title': 'Редагувати вакансію'
        }
    )


@staff_member_required
def vacancy_delete(request, pk):
    vacancy = get_object_or_404(Vacancy, pk=pk)

    if request.method == 'POST':
        vacancy.delete()
        return redirect('vacancy_list')

    return render(
        request,
        'vacancies/vacancy_confirm_delete.html',
        {'vacancy': vacancy}
    )
