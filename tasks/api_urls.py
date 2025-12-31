
from django.urls import path
from . import views

urlpatterns = [
    # Get all tasks (JSON)
    # URL: /api/tasks/
    path('tasks/', views.task_list, name='api_task_list'),

    # Create task (JSON)
    # URL: /api/tasks/create/
    path('tasks/create/', views.create_task, name='api_create_task'),

    # Update task (JSON)
    # URL: /api/tasks/update/1/
    path('tasks/update/<int:task_id>/', views.update_task, name='api_update_task'),

    # Delete task (JSON)
    # URL: /api/tasks/delete/1/
    path('tasks/delete/<int:task_id>/', views.delete_task, name='api_delete_task'),
]



# from django.urls import path
# from . import views

# urlpatterns = [
#     path("tasks/", views.api_task_list),
#     path("tasks/create/", views.api_create_task),
#     path("tasks/update/<int:task_id>/", views.api_update_task),
#     path("tasks/delete/<int:task_id>/", views.api_delete_task),
# ]
