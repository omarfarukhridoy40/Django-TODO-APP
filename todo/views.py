from django.shortcuts import render, redirect, get_object_or_404 
from django.http import HttpResponse
from .models import Task    

# Create your views here. 
def addtask(request):
    task = request.POST['task'] # Heres this task coming from html input fiels name called 'task' and added this into a variable
    Task.objects.create(task=task)  # Creating a new Task object and saving it to the database
    return redirect('home')  # Redirecting back to the home page after adding the task

def mark_as_done(request, pk):
    task = get_object_or_404(Task, pk=pk)
    #task = Task.objects.get(pk=pk)  # Fetching the Task object with the given primary key (pk)
    task.is_completed = True  # Marking the task as completed
    task.save()  # Saving the updated task back to the database
    return redirect('home')  # Redirecting back to the home page after marking the task as done

def undo_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    #task = Task.objects.get(pk=pk)  # Fetching the Task object with the given primary key (pk)
    task.is_completed = False  # Marking the task as not completed
    task.save()  # Saving the updated task back to the database
    return redirect('home')  # Redirecting back to the home page after undoing the task

def edit_task(request, pk):
    get_task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        updated_task = request.POST['task']
        get_task.task = updated_task
        get_task.save()
        return redirect('home')

    context = {'get_task': get_task}
    return render(request, 'edit_task.html', context)

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('home')



