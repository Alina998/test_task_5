from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from cash_flow_app.filters import DDSRecordFilter
from cash_flow_app.forms import (CategoryForm, DDSRecordForm, StatusForm,
                                 SubcategoryForm, TypeForm)
from cash_flow_app.models import Category, DDSRecord, Subcategory


def cashflow_list(request):
    """Функция, отображающая главную страницу со списком записей и возможностью их фильтрации"""
    qs = DDSRecord.objects.all()
    filterset = DDSRecordFilter(request.GET, queryset=qs)
    records = filterset.qs

    context = {
        "records": records,
        "filterset": filterset,
    }
    return render(request, "cash_flow_app/cashflow_list.html", context)


def add_status(request):
    """Функция, отображающая страницу добавления статуса"""
    if request.method == "POST":
        form = StatusForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("cashflow_create")
    else:
        form = StatusForm()
    # Перенаправление на главную страницу после сохранения
    return render(request, "cash_flow_app/status_form.html", {"form": form})


def add_type(request):
    """Функция, отображающая страницу добавления типа"""
    if request.method == "POST":
        form = TypeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("cashflow_create")
    else:
        form = TypeForm()
    return render(request, "cash_flow_app/type_form.html", {"form": form})


def add_category(request):
    """Функция, отображающая страницу добавления категории"""
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("cashflow_create")
    else:
        form = CategoryForm()
    return render(request, "cash_flow_app/category_form.html", {"form": form})


def add_subcategory(request):
    """Функция, отображающая страницу добавления подкатегории"""
    if request.method == "POST":
        form = SubcategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("cashflow_create")
    else:
        form = SubcategoryForm()
    return render(request, "cash_flow_app/subcategory_form.html", {"form": form})


def cashflow_create(request):
    """Функция, отображающая страницу добавления записи о ДДС"""
    if request.method == "POST":
        form = DDSRecordForm(request.POST)
        if form.is_valid():
            category_value = request.POST.get("category")
            if category_value == "add_category":
                return redirect("add_category")
            else:
                form.save()
                return redirect("cashflow_list")
    else:
        form = DDSRecordForm()
    return render(request, "cash_flow_app/cashflow_form.html", {"form": form})


def cashflow_edit(request, pk):
    """Функция, отображающая страницу редактирования записи о ДДС"""
    record = get_object_or_404(DDSRecord, pk=pk)
    if request.method == "POST":
        form = DDSRecordForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            return redirect("cashflow_list")
    else:
        form = DDSRecordForm(instance=record)
    return render(request, "cash_flow_app/cashflow_form.html", {"form": form})


def cashflow_delete(request, pk):
    """Функция, отображающая страницу удаления записи о ДДС"""
    record = DDSRecord.objects.get(pk=pk)
    if request.method == "POST":
        record.delete()
        return redirect("cashflow_list")
    return render(
        request, "cash_flow_app/cashflow_confirm_delete.html", {"record": record}
    )


def load_categories(request):
    """Функция, для отображения в списке категории в зависимости от типа"""
    type_id = request.GET.get("type_id")
    categories = Category.objects.filter(type_id=type_id).values("id", "name")
    return JsonResponse(list(categories), safe=False)


def load_subcategories(request):
    """Функция, для отображения в списке подкатегории в зависимости от категории"""
    category_id = request.GET.get("category_id")
    subcategories = Subcategory.objects.filter(category_id=category_id).values(
        "id", "name"
    )
    return JsonResponse(list(subcategories), safe=False)
