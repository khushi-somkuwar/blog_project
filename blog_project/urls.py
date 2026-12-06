from django.contrib import admin
from django.urls import path
from blog_app import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', views.home, name='home'),
    path('register/', views.user_registration, name='register'),
    path('list/', views.List_view.as_view(), name='list'),
    path('details/<int:id>/', views.Detail_view.as_view(), name='detail'),
    path('edit/<int:id>/', views.Edit_view.as_view(), name='edit'),
    path('delete/<int:id>/', views.Delete_view.as_view(), name='delete'),
    path('create/', views.Create_view.as_view(), name='create'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
