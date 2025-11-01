from django.shortcuts import render

# Create your views here.
from rest_framework import generics, permissions
from .serializers import NoteSerializer
from .models import Note

class NoteListCreateView(generics.ListCreateAPIView):
    serializer_class = NoteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Note.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
