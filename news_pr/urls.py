
from django.contrib import admin
from django.urls import path
from news_app.views import homepage,detail,category

from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',homepage,name='homepage'),
    path('detail/<int:id>/',detail,name='detail'),
    path('category/<int:category_id>/',category,name='category'),
    
]

urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)