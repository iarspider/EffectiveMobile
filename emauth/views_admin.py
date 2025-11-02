# emauth/views_admin.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .authentication import JWTAuthentication
from .permissions import RequirePermission
from .models import Role, User, UserRole, Permission, RolePermission


class AdminRolesView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [RequirePermission.as_perm("adminpanel", "manage")]

    def get(self, request):
        data = []
        for role in Role.objects.all():
            perms = []
            rps = role.role_permissions.select_related(
                'permission__resource',
                'permission__action'
            )
            for rp in rps:
                perms.append(rp.permission.code())

            data.append({
                "role_id": role.id,
                "role_name": role.name,
                "permissions": perms,
            })
        return Response({"roles": data})


class AdminGrantRoleView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [RequirePermission.as_perm("adminpanel", "manage")]

    def post(self, request, role_id):
        user_id = request.data.get("user_id")
        user = get_object_or_404(User, id=user_id)
        role = get_object_or_404(Role, id=role_id)

        UserRole.objects.get_or_create(user=user, role=role)
        return Response({"status": "ok"}, status=status.HTTP_200_OK)


class AdminAddPermissionToRoleView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [RequirePermission.as_perm("adminpanel", "manage")]

    def post(self, request, role_id):
        perm_code = request.data.get("permission")  # пример: "reports:update"
        res_name, action_name = perm_code.split(":", 1)

        perm = Permission.objects.select_related('resource', 'action').get(
            resource__name=res_name,
            action__name=action_name
        )
        role = get_object_or_404(Role, id=role_id)

        RolePermission.objects.get_or_create(role=role, permission=perm)
        return Response({"status": "ok"}, status=status.HTTP_200_OK)
