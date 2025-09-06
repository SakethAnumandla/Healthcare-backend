from django.urls import path
from .views import MappingListCreateView, MappingDetailView, PatientMappingsView

urlpatterns = [
    path('', MappingListCreateView.as_view(), name='mapping-list-create'),  # /api/mappings/
    path('<int:pk>/', MappingDetailView.as_view(), name='mapping-detail'),  # /api/mappings/<id>/
    path('patient/<int:patient_id>/', PatientMappingsView.as_view(), name='patient-mappings'),  # /api/mappings/patient/<patient_id>/
]
