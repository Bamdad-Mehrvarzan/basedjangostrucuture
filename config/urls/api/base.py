from django.urls import path, include


urlpatterns = [
    path('home/', include('apps.home.api.urls')),
    path('accounts/', include('apps.accounts.api.urls')),
]
