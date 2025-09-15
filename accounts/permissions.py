from rest_framework import permissions


class IsManager(permissions.BasePermission):
    """
    Allows access only to managers or admins.
    """
    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and getattr(user, "is_manager", False))

class IsOwnerOrManager(permissions.BasePermission):
    """
    Allow access to the object's owner or managers/admins.
    """
    def has_object_permission(self, request, view, obj):
        if not request.user.is_authenticated:
            return False
        if request.user.is_manager or request.user.is_superuser:
            return True
        return obj == request.user
