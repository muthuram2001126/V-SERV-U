from django.urls import path
from .views import ServiceRequestView, UserServiceRequestHistoryView,AdminServiceRequestChangeToCompletedView,AdminServiceRequestChangeToOngoingView,AdminServiceRequestUnassignedView,AdminServiceRequestOngoingView,AdminServiceRequestAllView

urlpatterns = [
    path('service-request/', ServiceRequestView.as_view(), name='create-service-request'),
    path('service-request/<uuid:pk>/', ServiceRequestView.as_view(), name='get-put-delete-service-request'),
    path('history/', UserServiceRequestHistoryView.as_view(), name='user-service-history'),
    path('service-request/<uuid:pk>/mark-as-ongoing/', AdminServiceRequestChangeToOngoingView.as_view({'patch': 'mark_as_ongoing'}), name='mark-as-ongoing'),
    path('service-request/<uuid:pk>/mark-as-completed/', AdminServiceRequestChangeToCompletedView.as_view({'patch': 'mark_as_completed'}), name='mark-as-completed'),
    path('service-request/unallocated/',AdminServiceRequestUnassignedView.as_view(),name='unallocated-service-requests'),
    path('service-request/ongoing/',AdminServiceRequestOngoingView.as_view(),name='ongoing-service-requests'),
    path('service-request/all/',AdminServiceRequestAllView.as_view(),name='all-service-requests'),

]
