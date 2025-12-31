# from django.test import TestCase
# from tasks.models import Task
# from django.urls import reverse

# class TaskTests(TestCase):

#     def test_create_task(self):
#         response = self.client.post(reverse('create_task'), {
#             'title': 'Test Task',
#             'description': 'Task description',
#             'due_date': '2025-12-31T12:00:00',
#             'status': True
#         })
#         self.assertEqual(response.status_code, 302)  # Check if redirected to task list

#     def test_task_list(self):
#         Task.objects.create(title='Test Task', description='Description', due_date='2025-12-31T12:00:00', status=True)
#         response = self.client.get(reverse('task_list'))
#         self.assertEqual(response.status_code, 200)
#         self.assertContains(response, 'Test Task')



import pytest
from django.urls import reverse
from tasks.db import create_tasks_table, insert_task

@pytest.mark.django_db
class TestTaskAPI:

    def setup_method(self):
        # This runs BEFORE every test
        create_tasks_table()

    def test_create_task(self, client):
        response = client.post(reverse('create_task'), {
            'title': 'Test Task',
            'description': 'Task description',
            'due_date': '2025-12-31T12:00:00',
            'status': True
        })

        assert response.status_code == 200
        assert response.json()['message'] == 'Task created successfully'

    def test_task_list(self, client):
        insert_task(
            title='Test Task',
            description='Description',
            due_date='2025-12-31T12:00:00',
            completed=True
        )

        response = client.get(reverse('task_list'))

        assert response.status_code == 200
        assert len(response.json()) == 1
