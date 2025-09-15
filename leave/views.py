from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework import viewsets, status
from .models import LeaveRequest
from .serializers import LeaveRequestSerializer
from accounts.models import User



class IsManager(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "MANAGER"



class LeaveRequestViewSet(viewsets.ModelViewSet):
    queryset = LeaveRequest.objects.all()
    serializer_class = LeaveRequestSerializer

    def get_queryset(self):
        user = self.request.user
        if user.role == "EMPLOYEE":
            return LeaveRequest.objects.filter(employee=user)
        elif user.role == "MANAGER":
            return LeaveRequest.objects.filter(status="PENDING")
        return LeaveRequest.objects.none()

    def perform_create(self, serializer):
        serializer.save(employee=self.request.user)

    @action(detail=True, methods=["post"], permission_classes=[IsManager])
    def approve(self, request, pk=None):
        leave = self.get_object()
        leave.status = "APPROVED"
        leave.manager = request.user
        leave.save()
        return Response({"message": "Leave approved"}, status=status.HTTP_200_OK)

    @action(detail=True, methods=["post"], permission_classes=[IsManager])
    def reject(self, request, pk=None):
        leave = self.get_object()
        leave.status = "REJECTED"
        leave.manager = request.user
        leave.save()
        return Response({"message": "Leave rejected"}, status=status.HTTP_200_OK)


