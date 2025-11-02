# emauth/urls.py
from django.urls import path
from .views_auth import RegisterView, LoginView
from .views_user import MeView, DeleteMeView
from .views_business import ReportsListView, ReportsUpdateView
from .views_admin import AdminRolesView, AdminGrantRoleView, AdminAddPermissionToRoleView

urlpatterns = [
    path('auth/register', RegisterView.as_view()),
    path('auth/login', LoginView.as_view()),

    path('me', MeView.as_view()),                # GET, PATCH
    path('me/delete', DeleteMeView.as_view()),   # DELETE

    path('reports', ReportsListView.as_view()),  # GET
    path('reports/<int:report_id>/update', ReportsUpdateView.as_view()),  # POST

    path('admin/roles', AdminRolesView.as_view()),  # GET
    path('admin/roles/<int:role_id>/grant', AdminGrantRoleView.as_view()),  # POST
    path('admin/roles/<int:role_id>/add-permission', AdminAddPermissionToRoleView.as_view()),  # POST
]
