from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from tasks.models import Task
from django.views.decorators.csrf import csrf_exempt
import json
import logging

# ==========================
# Configure logger
# ==========================
logger = logging.getLogger(__name__)

# ==========================
# Template view: list tasks
# ==========================
def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})

# ==========================
# Template view: create task
# ==========================
def create_task(request):
    if request.method == 'POST':
        # Handle form data
        title = request.POST['title']
        description = request.POST['description']
        due_date = request.POST['due_date']
        status = 'status' in request.POST  # checkbox returns True if checked
        task = Task.objects.create(title=title, description=description, due_date=due_date, status=status)

        # Logging
        logger.info(f"Task created (Template): {task.title} (ID: {task.id})")

        return redirect('task_list')
    return render(request, 'tasks/create_task.html')

# ==========================
# Template view: update task
# ==========================
def update_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        # Handle form submission
        task.title = request.POST['title']
        task.description = request.POST['description']
        task.due_date = request.POST['due_date']
        task.status = 'status' in request.POST
        task.save()

        # Logging
        logger.info(f"Task updated (Template): {task.title} (ID: {task.id})")

        return redirect('task_list')

    return render(request, 'tasks/update_task.html', {'task': task})

# ==========================
# Template view: delete task
# ==========================
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        logger.info(f"Task deleted (Template): {task.title} (ID: {task.id})")
        task.delete()
        return redirect('task_list')

    return render(request, 'tasks/delete_task.html', {'task': task})

# ==========================
# API view: create task (JSON)
# ==========================
@csrf_exempt
def api_create_task(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        task = Task.objects.create(
            title=data['title'],
            description=data['description'],
            due_date=data['due_date'],
            status=data['status']
        )

        # Logging
        logger.info(f"Task created (API): {task.title} (ID: {task.id})")

        return JsonResponse({
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "due_date": task.due_date,
            "status": task.status
        })
    return JsonResponse({"error": "POST request required"}, status=400)

# ==========================
# API view: update task (JSON)
# ==========================
@csrf_exempt
def api_update_task(request, task_id):
    if request.method == 'POST':
        data = json.loads(request.body)
        task = get_object_or_404(Task, id=task_id)
        task.title = data['title']
        task.description = data['description']
        task.due_date = data['due_date']
        task.status = data['status']
        task.save()

        # Logging
        logger.info(f"Task updated (API): {task.title} (ID: {task.id})")

        return JsonResponse({
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "due_date": task.due_date,
            "status": task.status
        })
    return JsonResponse({"error": "POST request required"}, status=400)

# ==========================
# API view: delete task (JSON)
# ==========================
@csrf_exempt
def api_delete_task(request, task_id):
    if request.method == 'POST':
        task = get_object_or_404(Task, id=task_id)

        # Logging
        logger.info(f"Task deleted (API): {task.title} (ID: {task.id})")

        task.delete()
        return JsonResponse({"message": "Task deleted successfully."})
    return JsonResponse({"error": "POST request required"}, status=400)
