"""
URL configuration for pdf_toolkit project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from pdf_tools import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('merge/', views.merge_pdfs_view, name='merge_pdfs'),
    path('split/', views.split_pdf_view, name='split_pdf'),
    path('ocr/', views.ocr_pdf_view, name='ocr_pdf'),
    path('word-to-pdf/', views.word_to_pdf_view, name='word_to_pdf'),
    path('history/', views.history_view, name='history'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)