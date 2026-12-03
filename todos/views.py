from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Todo


def index(request):
    return render(request, "todos/index.html", {"todos": Todo.objects.all()})


@require_POST
def add(request):
    title = request.POST.get("title", "").strip()
    if title:
        Todo.objects.create(title=title[:200])
    return redirect("index")


@require_POST
def toggle(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    todo.done = not todo.done
    todo.save()
    return redirect("index")


@require_POST
def delete(request, pk):
    get_object_or_404(Todo, pk=pk).delete()
    return redirect("index")
