from django.shortcuts import render

from django.views.generic import (
  TemplateView, ListView, DetailView,
  CreateView, UpdateView, DeleteView
)
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

from .models import Group, Membership


class GroupListView(LoginRequiredMixin,ListView):
  template_name = "group/group_list.html"
  context_object_name = "groups"
  model = Group

  # Filter by creator only
  # def get_queryset(self):
  #   return Group.objects.filter(created_by=self.request.user)


class GroupDetailView(LoginRequiredMixin, DetailView):
  template_name = "group/group_detail.html"
  context_object_name = "group"
  model = Group

  def get_context_data(self, **kwargs):
    context = super().get_context_data(**kwargs)
    if self.request.user == self.object.created_by:
      context["is_owner"] = True
    context["posts"] = self.object.posts.all()
    return context


class GroupCreateView(LoginRequiredMixin, CreateView):
  template_name = "group/group_form.html"
  model = Group
  fields = ["name", "description"]
  success_url = reverse_lazy("group:group_list")

  def form_valid(self, form):
    form.instance.created_by = self.request.user
    return super().form_valid(form)


class GroupUpdateView(LoginRequiredMixin, UpdateView):
  template_name = "group/group_form.html"
  model = Group
  fields = ["name", "description"]
  success_url = reverse_lazy("group:group_list")


class GroupDeleteView(LoginRequiredMixin, DeleteView):
  template_name = "group/group_confirm_delete.html"
  model = Group
  success_url = reverse_lazy("group:group_list")
