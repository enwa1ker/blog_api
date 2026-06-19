from django.shortcuts import get_object_or_404
from rest_framework import generics, permissions

from .models import Post, Comment
from .serializers import PostListSerializer, PostDetailSerializer, CommentSerializer
from .permissions import IsAuthorOrReadOnly


def get_accessible_post(request, post_id):
    queryset = Post.objects.all()
    if not request.user.is_authenticated:
        queryset = queryset.filter(is_published=True)
    return get_object_or_404(queryset, pk=post_id)


class PostListCreateView(generics.ListCreateAPIView):
    permission_classes = (permissions.IsAuthenticatedOrReadOnly,)

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Post.objects.select_related('author').all()
        return Post.objects.select_related('author').filter(is_published=True)

    def get_serializer_class(self):
        return PostListSerializer

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class PostDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PostDetailSerializer
    permission_classes = (permissions.IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly)

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Post.objects.select_related('author').all()
        return Post.objects.select_related('author').filter(is_published=True)


class CommentListCreateView(generics.ListCreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = (permissions.IsAuthenticatedOrReadOnly,)

    def get_queryset(self):
        post = get_accessible_post(self.request, self.kwargs['post_id'])
        return Comment.objects.select_related('author').filter(
            post=post,
            is_approved=True,
        )

    def perform_create(self, serializer):
        post = get_accessible_post(self.request, self.kwargs['post_id'])
        serializer.save(author=self.request.user, post=post)


class CommentDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CommentSerializer
    permission_classes = (permissions.IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly)

    def get_queryset(self):
        post = get_accessible_post(self.request, self.kwargs['post_id'])
        return Comment.objects.select_related('author').filter(
            post=post,
            is_approved=True,
        )
