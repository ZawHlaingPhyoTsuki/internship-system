from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Redirect root URL (/) to the login page
    path('', RedirectView.as_view(url='/login/', permanent=False)), 
    
    # Include accounts URLs
    path('', include('accounts.urls')),
]