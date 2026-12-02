from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse

from webapp.forms import TodoForm
from  webapp.models import Todo
from django.http import HttpResponseRedirect, HttpResponseNotFound, Http404

from django.views.generic import TemplateView, FormView



class IndexView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['todos'] = Todo.objects.all()
        return context


class TodoView(TemplateView):
    template_name = 'todo_view.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        pk = kwargs.get('pk')
        context['todo'] = Todo.objects.get(pk=pk)
        return context


class TodoCreateView(FormView):
    template_name = 'create_todo.html'
    form_class = TodoForm

    def form_valid(self, form):
        self.todo = form.save()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('todo_view', kwargs={'pk': self.todo.pk})

class TodoUpdateView(FormView):
    template_name = 'update_todo.html'
    form_class = TodoForm

    def dispatch(self, request, *args, **kwargs):
        self.todo = self.get_object()
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['todo'] = self.todo
        return context

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['instance'] = self.todo
        return kwargs

    def form_valid(self, form):
        self.todo = form.save()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('todo_view', kwargs={'pk': self.todo.pk})

    def get_object(self):
        pk = self.kwargs.get('pk')
        return get_object_or_404(Todo, pk=pk)

class TodoDeleteView(TemplateView):
    template_name = 'delete_todo.html'

    def get(self, request, *args, **kwargs):
        pk = kwargs.get('pk')
        todo = get_object_or_404(Todo, pk=pk)
        return self.render_to_response({'todo': todo})

    def post(self, request, *args, **kwargs):
        pk = kwargs.get('pk')
        todo = get_object_or_404(Todo, pk=pk)
        todo.delete()
        return redirect('todo_list')