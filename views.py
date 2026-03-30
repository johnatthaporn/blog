from django.shortcuts import render, redirect
from django.views.generic import CreateView, UpdateView, DeleteView, ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.urls import reverse_lazy

from .models import BlogModel
# Create your views here.
class BlogList(ListView):
    model = BlogModel
    context_object_name = "all"

class BlogDetail(DetailView):
    model = BlogModel

class BlogCreate(CreateView):
    model = BlogModel
    fields = ['subject','content']

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('blog:blog_list')

class BlogUpdate(UpdateView):
    model = BlogModel
    fields = ['subject','content']
    template_name = "blog/blogmodel_update.html"

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.author != self.request.user:
            return redirect("blog:blog_error")
        return super().dispatch(request, *args, **kwargs)

    def get_success_url(self):
        return reverse_lazy('blog:blog_detail', kwargs={'pk': self.object.pk})

class BlogDelete(DeleteView):
    model = BlogModel

    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.author != self.request.user:
            return redirect("blog:blog_error")
        return super().dispatch(request, *args, **kwargs)

    def get_success_url(self):
        return reverse_lazy('blog:blog_list')
