from django.shortcuts import render
from rest_framework.views import APIView
# Create your views here.
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import ServiceRequest
from .serializers import ServiceRequestSerializer

from rest_framework.decorators import action
from .permissions import IsAdminUser
from rest_framework import status, viewsets
from rest_framework.response import Response

# class CreateServiceRequestView(generics.CreateAPIView):
#     """
#     Create a service request.
#     """
#     permission_classes = [IsAuthenticated]
#     queryset = ServiceRequest.objects.all()
#     serializer_class = ServiceRequestSerializer

#     def perform_create(self, serializer):
#         # Attach the logged-in user to the request
#         serializer.save(user=self.request.user)

class ServiceRequestView(APIView):
    """
    Create, read, update, and delete a service request.
    """
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return ServiceRequest.objects.get(pk=pk, user=self.request.user)
        except ServiceRequest.DoesNotExist:
            return None

    def get(self, request, pk=None):
        if pk:
            service_request = self.get_object(pk)
            if service_request is None:
                return Response(status=status.HTTP_404_NOT_FOUND)
            serializer = ServiceRequestSerializer(service_request)
        else:
            service_requests = ServiceRequest.objects.filter(user=request.user)
            serializer = ServiceRequestSerializer(service_requests, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ServiceRequestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        service_request = self.get_object(pk)
        if service_request is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = ServiceRequestSerializer(service_request, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        service_request = self.get_object(pk)
        if service_request is None:
            return Response({"message":"service request not found"},status=status.HTTP_404_NOT_FOUND)
        service_request.delete()
        return Response({"message":"service request deleted successfully"},status=status.HTTP_204_NO_CONTENT)
    
class UserServiceRequestHistoryView(generics.ListAPIView):
    serializer_class = ServiceRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ServiceRequest.objects.filter(user=self.request.user)

class AdminServiceRequestChangeToOngoingView(viewsets.ViewSet):
    """
    Admin-specific view for handling service requests.
    """
    permission_classes = [IsAuthenticated, IsAdminUser]

    @action(detail=True, methods=["PATCH"])
    def mark_as_ongoing(self, request, pk=None):
        """
        Mark a service request as ongoing.
        """
        try:
            service_request = ServiceRequest.objects.get(id=pk)
            if service_request.service_status != "ongoing":
                service_request.service_status = "ongoing"
                service_request.save()
                return Response(
                    {"message": "Service request marked as ongoing."},
                    status=status.HTTP_200_OK,
                )
            return Response(
                {"error": "Service request is already ongoing."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        except ServiceRequest.DoesNotExist:
            return Response(
                {"error": "Service request not found."},
                status=status.HTTP_404_NOT_FOUND,
            )
        


class AdminServiceRequestChangeToCompletedView(viewsets.ViewSet):
    """
    Admin-specific view for handling service requests.
    """
    permission_classes = [IsAuthenticated, IsAdminUser]

    @action(detail=True, methods=["PATCH"])
    def mark_as_completed(self, request, pk=None):
        """
        Mark a service request as completed.
        """
        try:
            service_request = ServiceRequest.objects.get(id=pk)
            if service_request.service_status != "completed":
                service_request.service_status = "completed"
                service_request.save()
                return Response(
                    {"message": "Service request marked as completed."},
                    status=status.HTTP_200_OK,
                )
            return Response(
                {"error": "Service request is already completed."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        except ServiceRequest.DoesNotExist:
            return Response(
                {"error": "Service request not found."},
                status=status.HTTP_404_NOT_FOUND,
            )
        

class AdminServiceRequestUnassignedView(generics.ListAPIView):
    """
    Admin-specific view for listing unassigned service requests.
    """
    permission_classes = [IsAuthenticated, IsAdminUser]
    serializer_class = ServiceRequestSerializer

    def get_queryset(self):
        return ServiceRequest.objects.filter(service_status="unassigned")
    
class AdminServiceRequestOngoingView(generics.ListAPIView):
    """
    Admin-specific view for listing unassigned service requests.
    """
    permission_classes = [IsAuthenticated, IsAdminUser]
    serializer_class = ServiceRequestSerializer

    def get_queryset(self):
        return ServiceRequest.objects.filter(service_status="ongoing")
    
class AdminServiceRequestAllView(generics.ListAPIView):
    """
    Admin-specific view for listing unassigned service requests.
    """
    permission_classes = [IsAuthenticated, IsAdminUser]
    serializer_class = ServiceRequestSerializer

    def get_queryset(self):
        return ServiceRequest.objects.all()