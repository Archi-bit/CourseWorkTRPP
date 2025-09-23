from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView
from .models import Task, Category
from django.urls import reverse_lazy
from .forms import TaskForm
from django.db.models import Q


class TaskListView(ListView):
    model = Task
    template_name = "tasks/task_list.html"
    context_object_name = "tasks"
    def get_queryset(self):
        queryset = Task.objects.all()
        category = self.request.GET.get("category")
        search = self.request.GET.get("search", "").strip()

        if category:
            queryset = queryset.filter(category_id=category)
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) | Q(description__icontains=search)
            )
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = Category.objects.all()
        return context
    
class TaskDetailView(DetailView):
    model = Task
    template_name = "tasks/task_detail.html"
    context_object_name = "task"


class TaskCreateView(CreateView):
    model = Task
    form_class = TaskForm
    template_name = "tasks/task_form.html"
    success_url = reverse_lazy("task_list")
