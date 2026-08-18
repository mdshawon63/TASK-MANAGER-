"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from tasks.views import task_list,task_create,task_detail,task_update,task_delete

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', view=task_list,name='task_list'),
    path('task-create', view=task_create,name='task_create'),
    path('task/<int:pk>/', view=task_detail, name='task_detail'),
    path('task/<int:pk>/edit/', view=task_update, name='task_update'),
    path('task/<int:pk>/delete/', view=task_delete, name='task_delete'),

]

