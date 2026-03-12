from rest_framework import generics, permissions
from drf_spectacular.utils import extend_schema
from .models import Project, BlogPost, PriseDeContact
from .serializer import (
    ProjectSerializer,
    BlogPostSerializer,
    PriseDeContactSerializer,
)


@extend_schema(tags=["Projets"])
class ProjetListCreateView(generics.ListCreateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(tags=["Projets"])
class ProjetDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(tags=["Blog"])
class BlogPostListCreateView(generics.ListCreateAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        return BlogPost.objects.filter(is_published=True).order_by("-published_at")


@extend_schema(tags=["Blog"])
class BlogPostDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"


@extend_schema(tags=["Contact"])
class ContactCreateView(generics.CreateAPIView):
    queryset = PriseDeContact.objects.all()
    serializer_class = PriseDeContactSerializer
    permission_classes = [permissions.AllowAny]