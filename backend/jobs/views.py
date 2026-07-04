from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Job, JobCategory, JobStatus
from .serializers import JobSerializer
from .services import (
    duplicate_job,
    get_city_distribution,
    get_next_display_order,
    get_state_distribution,
    get_status_distribution,
)


class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def perform_create(self, serializer):
        serializer.save(display_order=get_next_display_order())

    @action(detail=True, methods=['post'], url_path='duplicate')
    def duplicate(self, request, pk=None):
        source_job = self.get_object()
        duplicated = duplicate_job(source_job)
        serializer = self.get_serializer(duplicated)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class JobAnalyticsView(APIView):
    def get(self, request):
        return Response(
            {
                'status_distribution': get_status_distribution(),
                'city_distribution': get_city_distribution(),
                'state_distribution': get_state_distribution(),
            }
        )


class JobChoicesView(APIView):
    def get(self, request):
        return Response(
            {
                'statuses': [{'value': value, 'label': label} for value, label in JobStatus.choices],
                'categories': [{'value': value, 'label': label} for value, label in JobCategory.choices],
            }
        )
