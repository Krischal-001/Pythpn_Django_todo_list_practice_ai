from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo

def todo_list(request):
    if request.method == "POST":
        title = request.POST.get("title")
        if title:
            Todo.objects.create(title=title)
        return redirect("todo_list")

    todos = Todo.objects.all()
    return render(request, "to_do_app/todo_list.html", {"todos": todos})

def delete_todo(request, todo_id):
    task = get_object_or_404(Todo, id=todo_id)
    task.delete()
    return redirect("todo_list")

def toggle_complete(request, todo_id):
    task = get_object_or_404(Todo, id=todo_id)
    task.completed = not task.completed
    task.save()
    return redirect("todo_list")
