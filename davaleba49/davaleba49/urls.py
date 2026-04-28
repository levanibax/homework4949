
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]

from django.urls import path
from .views import SendEmailView

urlpatterns = [
    path('send-email/', SendEmailView.as_view()),
]