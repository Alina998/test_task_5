from django.contrib import admin

from cash_flow_app.models import Category, DDSRecord, Status, Subcategory, Type

admin.site.register(Status)
admin.site.register(Type)
admin.site.register(Category)
admin.site.register(Subcategory)
admin.site.register(DDSRecord)
