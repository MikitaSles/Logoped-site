from django.contrib import admin
from django.urls import path
from clinic import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('services/', views.services, name='services'),
    path('services/<int:pk>/', views.service_detail, name='service_detail'),
    path('specialist/<int:pk>/', views.specialist_detail, name='specialist_detail'),
    path('booking/', views.booking, name='booking'),
    path('thanks/', views.thanks, name='thanks'),
    path('contacts/',views.contacts,name='contacts'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)