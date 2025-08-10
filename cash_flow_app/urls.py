from django.urls import path

from cash_flow_app.views import (add_category, add_status, add_subcategory,
                                 add_type, cashflow_create, cashflow_delete,
                                 cashflow_edit, cashflow_list, load_categories,
                                 load_subcategories)

urlpatterns = [
    path("", cashflow_list, name="cashflow_list"),
    path("create/", cashflow_create, name="cashflow_create"),
    path("edit/<int:pk>/", cashflow_edit, name="cashflow_edit"),
    path("delete/<int:pk>/", cashflow_delete, name="cashflow_delete"),
    path("add-status/", add_status, name="add_status"),
    path("add-type/", add_type, name="add_type"),
    path("add-category/", add_category, name="add_category"),
    path("add_subcategories/", add_subcategory, name="add_subcategory"),
    path("ajax/load-categories/", load_categories, name="load_categories"),
    path("ajax/load-subcategories/", load_subcategories, name="load_subcategories"),
]
