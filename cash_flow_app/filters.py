import django_filters
from django import forms

from cash_flow_app.models import Category, DDSRecord, Status, Subcategory, Type


class DDSRecordFilter(django_filters.FilterSet):
    """Класс для фильтрации записей по дате, статусу, типу, категории и подкатегории"""

    created_at_after = django_filters.DateFilter(
        field_name="created_at",
        lookup_expr="gte",
        label="Дата с",
        widget=forms.DateInput(attrs={"type": "date", "class": "form-control"}),
    )

    created_at_before = django_filters.DateFilter(
        field_name="created_at",
        lookup_expr="lte",
        label="Дата по",
        widget=forms.DateInput(attrs={"type": "date", "class": "form-control"}),
    )

    status = django_filters.ModelChoiceFilter(
        queryset=Status.objects.all(),
        label="Статус",
        widget=forms.Select(attrs={"class": "form-control"}),
    )
    type = django_filters.ModelChoiceFilter(
        queryset=Type.objects.all(),
        label="Тип",
        widget=forms.Select(attrs={"class": "form-control"}),
    )
    category = django_filters.ModelChoiceFilter(
        queryset=Category.objects.all(),
        label="Категория",
        widget=forms.Select(attrs={"class": "form-control"}),
    )
    subcategory = django_filters.ModelChoiceFilter(
        queryset=Subcategory.objects.all(),
        label="Подкатегория",
        widget=forms.Select(attrs={"class": "form-control"}),
    )

    class Meta:
        model = DDSRecord
        fields = [
            "created_at_after",
            "created_at_before",
            "status",
            "type",
            "category",
            "subcategory",
        ]
