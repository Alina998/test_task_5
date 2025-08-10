from django import forms

from cash_flow_app.models import Category, DDSRecord, Status, Subcategory, Type


class StatusForm(forms.ModelForm):
    """Форма для создания статуса"""

    class Meta:
        model = Status
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                }
            ),
        }


class TypeForm(forms.ModelForm):
    """Форма для создания типа"""

    class Meta:
        model = Type
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Введите новый тип"}
            ),
        }


class CategoryForm(forms.ModelForm):
    """Форма для создания категории"""

    class Meta:
        model = Category
        fields = ["name", "type"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Введите новую категорию",
                }
            ),
        }


class SubcategoryForm(forms.ModelForm):
    """Форма для создания подкатегории"""

    class Meta:
        model = Subcategory
        fields = ["name", "category"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Введите новую подкатегорию",
                }
            ),
        }


class DDSRecordForm(forms.ModelForm):
    """Форма для создания записи о движении денежных средств"""

    # Статус записи
    status = forms.ModelChoiceField(
        queryset=Status.objects.all(),
        empty_label="Выберите статус",
        widget=forms.Select(attrs={"class": "form-control"}),
    )
    # Тип записи
    type = forms.ModelChoiceField(
        queryset=Type.objects.all(),
        empty_label="Выберите тип",
        widget=forms.Select(attrs={"class": "form-control"}),
    )
    # Категория записи
    category = forms.ChoiceField(
        choices=[],
        required=False,
        widget=forms.Select(attrs={"class": "form-control"}),
    )
    # Подкатегория записи
    subcategory = forms.ChoiceField(
        choices=[],
        required=False,
        widget=forms.Select(attrs={"class": "form-control"}),
    )

    class Meta:
        model = DDSRecord
        fields = [
            "created_at",
            "status",
            "type",
            "category",
            "subcategory",
            "amount",
            "comment",
        ]
        widgets = {
            "created_at": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}
            ),
            "status": forms.Select(attrs={"class": "form-control"}),
            "type": forms.Select(attrs={"class": "form-control"}),
            "amount": forms.NumberInput(
                attrs={"class": "form-control", "placeholder": "Введите сумму"}
            ),
            "comment": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Введите комментарий",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Добавляем опцию "Добавить статус..."
        status_choices = list(self.fields["status"].choices)
        status_choices.append(("add_status", "Добавить статус..."))
        self.fields["status"].choices = status_choices

        # Добавляем опцию "Добавить тип..."
        type_choices = list(self.fields["type"].choices)
        type_choices.append(("add_type", "Добавить тип..."))
        self.fields["type"].choices = type_choices

        data = self.data or {}
        # Получаем текущее значение типа для отображения соответствующих категорий
        type_val = data.get("type") or (
            self.instance.type.pk if self.instance.pk else None
        )
        category_val = data.get("category") or (
            self.instance.category_id if self.instance.pk else None
        )

        # Формируем список категорий по типу
        if type_val and type_val != "add_type":
            try:
                type_id = int(type_val)
                qs_categories = Category.objects.filter(type_id=type_id)
            except (ValueError, TypeError):
                qs_categories = Category.objects.none()
        else:
            qs_categories = Category.objects.all()

        category_choices = [("", "Выберите категорию")]
        category_choices += list(qs_categories.values_list("id", "name"))

        # Добавляем опцию "Добавить категорию..."
        if qs_categories.exists():
            category_choices.append(("add_category", "Добавить категорию..."))

        self.fields["category"].choices = category_choices

        # Формируем список подкатегорий по категории
        if category_val and category_val != "add_category":
            try:
                category_id = int(category_val)
                qs_subcategories = Subcategory.objects.filter(category_id=category_id)
            except (ValueError, TypeError):
                qs_subcategories = Subcategory.objects.none()
        else:
            qs_subcategories = Subcategory.objects.none()

        subcategory_choices = [("", "Выберите подкатегорию")]
        subcategory_choices += list(qs_subcategories.values_list("id", "name"))

        if qs_subcategories.exists():
            subcategory_choices.append(("add_subcategory", "Добавить подкатегорию..."))

        self.fields["subcategory"].choices = subcategory_choices

    def clean(self):
        cleaned_data = super().clean()

        # Обработка опции "Добавить категорию"
        category_value = cleaned_data.get("category")
        if category_value:
            if isinstance(category_value, str) and category_value == "add_category":
                pass
            elif category_value != "":
                try:
                    cat_obj = Category.objects.get(pk=category_value)
                    cleaned_data["category"] = cat_obj
                except Category.DoesNotExist:
                    raise forms.ValidationError("Выбрана недопустимая категория.")
            else:
                cleaned_data["category"] = None

        # Обработка опции "Добавить подкатегорию"
        subcat_value = cleaned_data.get("subcategory")
        if subcat_value:
            if isinstance(subcat_value, str) and subcat_value == "add_subcategory":
                pass
            elif subcat_value != "":
                try:
                    subcat_obj = Subcategory.objects.get(pk=subcat_value)
                    # Проверка соответствия подкатегории выбранной категории
                    cat_pk_from_subcat = str(subcat_obj.category.pk)
                    cat_pk_from_form = (
                        str(cleaned_data.get("category").pk)
                        if isinstance(cleaned_data.get("category"), Category)
                        else str(cleaned_data.get("category"))
                    )
                    if cat_pk_from_subcat != cat_pk_from_form:
                        raise forms.ValidationError(
                            "Подкатегория не соответствует выбранной категории."
                        )
                    cleaned_data["subcategory"] = subcat_obj
                except Subcategory.DoesNotExist:
                    raise forms.ValidationError("Выбрана недопустимая подкатегория.")
            else:
                cleaned_data["subcategory"] = None

        return cleaned_data
