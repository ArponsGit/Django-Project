#from django.contrib import admin
#from django.urls import path, include # include is important
#urlpatterns = [
 #path('admin/', admin.site.urls),
 #path('', include('myapp.urls')), # route root URL to myapp
#]
from django.contrib import admin
from django.urls import path, include
urlpatterns = [
 path('admin/', admin.site.urls),
 path('', include('app1.urls')),
]