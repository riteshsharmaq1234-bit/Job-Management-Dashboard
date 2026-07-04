from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import JobAnalyticsView, JobChoicesView, JobViewSet

router = DefaultRouter()
router.register('jobs', JobViewSet, basename='job')

urlpatterns = [
    path('', include(router.urls)),
    path('analytics/', JobAnalyticsView.as_view(), name='job-analytics'),
    path('choices/', JobChoicesView.as_view(), name='job-choices'),
]
