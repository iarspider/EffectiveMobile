from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .authentication import JWTAuthentication
from .permissions import RequirePermission  # можно потребовать, например, "users:update" к себе же, но минимум - просто аутентификацию
from .serializers import UserProfileSerializer, UpdateProfileSerializer

class MeView(APIView):
    authentication_classes = [JWTAuthentication]

    def get(self, request):
        user = getattr(request, 'user_obj', None)
        if not user:
            return Response({"detail": "Auth required"}, status=status.HTTP_401_UNAUTHORIZED)

        return Response(UserProfileSerializer(user).data)

    def patch(self, request):
        user = getattr(request, 'user_obj', None)
        if not user:
            return Response({"detail": "Auth required"}, status=status.HTTP_401_UNAUTHORIZED)

        ser = UpdateProfileSerializer(user, data=request.data, partial=True)
        ser.is_valid(raise_exception=True)
        ser.save()
        return Response(UserProfileSerializer(user).data)


class DeleteMeView(APIView):
    authentication_classes = [JWTAuthentication]

    def delete(self, request):
        user = getattr(request, 'user_obj', None)
        if not user:
            return Response({"detail": "Auth required"}, status=status.HTTP_401_UNAUTHORIZED)

        user.is_active = False
        user.save()

        return Response(status=status.HTTP_204_NO_CONTENT)