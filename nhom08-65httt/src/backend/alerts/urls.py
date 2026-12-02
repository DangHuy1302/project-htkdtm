from django.urls import path

from .views import AlertActions, AlertAssignmentView, AlertDetail, AlertList


urlpatterns = [
    path("", AlertList.as_view(), name="alert-api-list"),
    path("<int:pk>/", AlertDetail.as_view(), name="alert-api-detail"),
    path("<int:pk>/actions/", AlertActions.as_view(), name="alert-api-actions"),
    path("<int:pk>/assignment/", AlertAssignmentView.as_view(), name="alert-api-assignment"),
]
