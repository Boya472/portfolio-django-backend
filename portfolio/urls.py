from django.urls import path
from .views import (
    ProjetListCreateView,
    ProjetDetailView,
    BlogPostListCreateView,
    BlogPostDetailView,
    ContactCreateView,
)

urlpatterns = [
    path("projets/", ProjetListCreateView.as_view(), name="projet-list-create"),
    path("projets/<int:pk>/", ProjetDetailView.as_view(), name="projet-detail"),

    path("blog/", BlogPostListCreateView.as_view(), name="blog-list-create"),
    path("blog/<slug:slug>/", BlogPostDetailView.as_view(), name="blog-detail"),

    path("contact/", ContactCreateView.as_view(), name="contact-create"),
]