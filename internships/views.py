
from rest_framework import generics

from .models import InternshipRequest
from .serializers import InternshipRequestSerializer


# GET all requests and POST a new request
class InternshipRequestListCreateView(generics.ListCreateAPIView):
    serializer_class = InternshipRequestSerializer

    def get_queryset(self):
        qs = InternshipRequest.objects.all()
        status = self.request.query_params.get('status')
        if status:
            qs = qs.filter(status=status.upper())
        return qs

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)


# GET one request, UPDATE it, or DELETE it
class InternshipRequestDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer
