


from django.contrib import admin
from django.urls import path, include
from pages import views   # galing sa pages app

urlpatterns = [
    path('admin/', admin.site.urls),

    # Pages app
    path('', views.base, name='base'),   # http://127.0.0.1:8000/
    path('home/', views.home, name='home'),
    path('about/', views.about, name='about'),

    # Announcements app
    path('announcements/', include('announcements.urls')),  
]
