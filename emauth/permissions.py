# emauth/permissions.py
from rest_framework.permissions import BasePermission
from rest_framework import exceptions

class RequirePermission(BasePermission):
    required_resource = None
    required_action = None

    @classmethod
    def as_perm(cls, resource, action):
        class _ConcreteRequirePermission(cls):
            required_resource = resource
            required_action = action
        return _ConcreteRequirePermission

    def has_permission(self, request, view):
        user = getattr(request, 'user_obj', None)
        if not user:
            raise exceptions.NotAuthenticated("Auth required")

        required_code = f"{self.required_resource}:{self.required_action}"

        perms = getattr(request, 'user_permissions', set())
        if required_code in perms:
            return True

        raise exceptions.PermissionDenied("Forbidden")
