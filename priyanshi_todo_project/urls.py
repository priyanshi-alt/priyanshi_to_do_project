"""
URL configuration for priyanshi_todo_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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

urlpatterns = [
    path('admin/', admin.site.urls),
]


from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('tasks.urls')),
]

from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

# Redirect root '/' to /tasks/
def home_redirect(request):
    return redirect('/tasks/')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_redirect),                # Redirect '/' to '/tasks/'
    path('tasks/', include('tasks.urls')), # Template views
    path('api/', include('tasks.api_urls')), # API endpoints
]



# from django.contrib import admin
# from django.urls import path, include
# from django.shortcuts import redirect

# # Redirect root URL "/" to task list page
# def home_redirect(request):
#     return redirect('/tasks/')

# urlpatterns = [
#     # Django admin
#     path('admin/', admin.site.urls),

#     # Root redirect
#     path('', home_redirect),

#     # Template-based task views
#     # Example: /tasks/, /tasks/create/
#     path('tasks/', include('tasks.urls')),

#     # API endpoints
#     # Example: /api/tasks/, /api/tasks/create/
#     path('api/', include('tasks.api_urls')),
# ]
