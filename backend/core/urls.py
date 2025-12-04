from django.urls import path,include
from . import views
from django.contrib.auth import views as auth_views
from rest_framework.routers import DefaultRouter
from .views import ProjectViewSet,dashboard_view
from .views import add_project, dashboard_data


router = DefaultRouter()
router.register(r'projects', ProjectViewSet, basename='project')

urlpatterns = [
    path('', views.home, name='home'),
    path('submit-project/', views.submit_project, name='submit_project'),
    path('my-projects/', views.my_projects, name='my_projects'),
    path('review-projects/', views.review_projects, name='review_projects'),
    path('give-feedback/<int:project_id>/', views.give_feedback, name='give_feedback'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', views.custom_logout, name='custom_logout'),
    path('signup/', views.signup, name='signup'),
    path('student-projects/', views.student_projects, name='student_projects'),
    path('profile/', views.profile_view, name='profile'),
    # path('project/<int:project_id>/<str:action>/', views.update_project_status, name='update_project_status'),
    path('api/', include(router.urls)),
    # path('reviewer-dashboard/', views.reviewer_dashboard, name='reviewer_dashboard'),
    path('project/<int:project_id>/', views.project_detail, name='project_detail'),
    path('my-feedbacks/', views.my_feedbacks, name='my_feedbacks'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('api/projects/', add_project),
    path('api/dashboard/', dashboard_data),
]



