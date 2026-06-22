from rest_framework import permissions


class IsOwner(permissions.BasePermission):
    """Only the owner of the object can edit or delete it"""
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user


class IsOwnerOrReadOnly(permissions.BasePermission):
    """Anyone can read, only owner can edit/delete"""
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.user == request.user