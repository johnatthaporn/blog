from django.urls import path
from .views import BlogCreate, BlogDetail, BlogDelete, BlogList, BlogUpdate
from django.views.generic import TemplateView

app_name = "blog"

urlpatterns = [
    path("", BlogList.as_view(), name="blog_list"),
    path("<int:pk>/", BlogDetail.as_view(), name="blog_detail"),
    path("create/", BlogCreate.as_view(), name="blog_create"),
    path("<int:pk>/update/", BlogUpdate.as_view(), name="blog_update"),
    path("<int:pk>/delete/", BlogDelete.as_view(), name="blog_delete"),
    path("notyour/", TemplateView.as_view(template_name="blog/error.html"), name="blog_error")

]