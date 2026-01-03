from django.urls import path
from . import views

urlpatterns = [
    path('addtask/', views.addtask, name='addtask'),
    path('mark_as_done/<int:pk>/', views.mark_as_done, name='mark_as_done'),
    path('undo_task/<int:pk>/', views.undo_task, name='undo_task'),
    path('edit_task/<int:pk>/', views.edit_task, name='edit_task'),
    path('delete_task/<int:pk>/', views.delete_task, name='delete_task'),
]