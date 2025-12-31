


from django.urls import path
from . import views

urlpatterns = [
    # Home page – show all tasks
    # URL: /tasks/
    path('', views.task_list, name='task_list'),

    # Create a new task (HTML form)
    # URL: /tasks/create/
    path('create/', views.create_task, name='create_task'),

    # Update task (HTML form)
    # URL: /tasks/update/1/
    path('update/<int:task_id>/', views.update_task, name='update_task'),

    # Delete task (confirmation page)
    # URL: /tasks/delete/1/
    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),
]


# from django.urls import path
# from . import views

# urlpatterns = [
#     path("", views.task_list, name="task_list"),
#     path("create/", views.create_task, name="create_task"),
#     path("update/<int:task_id>/", views.update_task_view, name="update_task"),
#     path("delete/<int:task_id>/", views.delete_task_view, name="delete_task"),
# ]




