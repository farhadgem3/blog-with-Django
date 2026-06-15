from django.contrib import admin
from .models import article , categury , Coment , massage , like

# Register your models here.
admin.site.site_header = "مدیریت وبسایت بلاگ"
admin.site.site_title = "مدیریت بلاگ"
admin.site.index_title = "مدیریت محتوا"

admin.site.register(article)
admin.site.register(categury)
admin.site.register(Coment)
admin.site.register(massage)
admin.site.register(like)