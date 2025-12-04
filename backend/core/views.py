from django.shortcuts import render, redirect, get_object_or_404
from .nlp_utils import summarize_description
from rest_framework.permissions import AllowAny
from django.contrib.auth.decorators import login_required
from .forms import FeedbackForm, CustomUserCreationForm, ProjectSubmissionForm
from .models import Project, Feedback
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.views.decorators.csrf import csrf_protect
from rest_framework.decorators import api_view, permission_classes
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import ProjectSerializer
from django.contrib.auth.decorators import user_passes_test
from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django.db.models import Prefetch
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Project
from collections import Counter

@api_view(['GET'])
def dashboard_data(request):
    projects = Project.objects.all()
    total = projects.count()
    departments = Counter([p.department for p in projects])
    statuses = Counter([p.status for p in projects])

    return Response({
        "total_projects": total,
        "projects_by_department": departments,
        "projects_by_status": statuses
    })



@api_view(['POST'])
def add_project(request):
    serializer = ProjectSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

@api_view(['GET'])
def hello(request):
    return Response({"message": "Hello from Django!"})


def is_reviewer(user):
    return user.is_authenticated and hasattr(user, 'role') and user.role == 'teacher'


@login_required
@user_passes_test(is_reviewer)
def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    feedback = None

    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.reviewer = request.user
            feedback.project = project
            feedback.save()

            # Update project status based on is_approved
            if feedback.is_approved:
                project.status = 'approved'
            else:
                project.status = 'rejected'
            project.save()
            return redirect('reviewer_dashboard')
    else:
        form = FeedbackForm()

    return render(request, 'core/project_detail.html', {
        'project': project,
        'form': form,
        'feedback': feedback
    })


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        user = self.request.user
        # Check if user is authenticated and has role attribute before accessing it
        if user.is_authenticated and hasattr(user, 'role'):
            if user.role == 'student':
                return Project.objects.filter(student=user)
            elif user.role == 'teacher':
                return Project.objects.all()
            return Project.objects.none()
        else:
            # For anonymous users or users without a role attribute
            return Project.objects.all()  # Or return a filtered set appropriate for public viewing

    def perform_create(self, serializer):
        if self.request.user.is_authenticated:
            serializer.save(student=self.request.user)
        else:
            serializer.save()
        
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def approve(self, request, pk=None):
        if not hasattr(request.user, 'role') or request.user.role != 'teacher':
            return Response({'error': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        project = self.get_object()
        project.status = 'approved'
        project.save()
        return Response({'status': 'Project approved'})

    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def reject(self, request, pk=None):
        if not hasattr(request.user, 'role') or request.user.role != 'teacher':
            return Response({'error': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        project = self.get_object()
        project.status = 'rejected'
        project.save()
        return Response({'status': 'Project rejected'})


@login_required
def profile_view(request):
    user = request.user
    projects = None
    feedbacks_by_project = {}

    if hasattr(user, 'role'):
        if user.role == 'student':
            projects = Project.objects.filter(student=user)
            for project in projects:
                feedbacks = Feedback.objects.filter(project=project)
                feedbacks_by_project[project.id] = feedbacks

        elif user.role == 'reviewer':
            feedbacks = Feedback.objects.filter(reviewer=user)
            return render(request, 'core/profile.html', {
                'user': user,
                'feedbacks': feedbacks
            })

    return render(request, 'core/profile.html', {
        'user': user,
        'projects': projects,
        'feedbacks_by_project': feedbacks_by_project
    })
    
@csrf_protect
def custom_logout(request):
    if request.method == "POST":
        print("Logout triggered!") 
        logout(request)
        messages.info(request, 'You have been logged out.')
        return redirect('login')
    else:
        return redirect('home')


def home(request):
    return render(request, 'core/home.html')


def submit_project(request):
    if request.method == 'POST':
        form = ProjectSubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.student = request.user
            project.abstract = summarize_description(project.description)
            project.save()
            messages.success(request, "Project submitted successfully with generated summary!")
            return redirect('my_projects')
    else:
        form = ProjectSubmissionForm()

    return render(request, 'core/submit_project.html', {'form': form})


@login_required
def student_projects(request):
    if not hasattr(request.user, 'role') or request.user.role != 'student':
        return redirect('home')

    projects = Project.objects.filter(student=request.user).prefetch_related('feedbacks')
    return render(request, 'core/student_projects.html', {'projects': projects})


@login_required
def my_projects(request):
    if hasattr(request.user, 'role') and request.user.role == 'student':
        query = request.GET.get('q', '')
        status_filter = request.GET.get('status', '')

        projects = Project.objects.filter(student=request.user).order_by('-created_at')

        if query:
            projects = projects.filter(title__icontains=query)
        if status_filter:
            projects = projects.filter(status=status_filter)

        projects = projects.order_by('-created_at')

        context = {
            'projects': projects,
            'query': query,
            'status_filter': status_filter,
        }
        return render(request, 'core/student_projects.html', context)
    else:
        return redirect('home')


@login_required
def review_projects(request):
    if not hasattr(request.user, 'role') or request.user.role != 'teacher':
        return redirect('home')

    status = request.GET.get('status', 'pending')  # Default to pending

    if status == 'all':
        projects = Project.objects.all().order_by('-created_at')
    else:
        projects = Project.objects.filter(status=status).order_by('-created_at')

    projects = projects.order_by('-created_at')

    return render(request, 'core/review_projects.html', {
        'projects': projects,
        'selected_status': status
    })


@login_required
def give_feedback(request, project_id):
    project = get_object_or_404(Project, id=project_id)

    if not hasattr(request.user, 'role') or request.user.role != 'teacher':
        return redirect('home')

    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.project = project
            feedback.reviewer = request.user
            feedback.save()
            messages.success(request, "Feedback submitted successfully.")
            return redirect('review_projects')
    else:
        form = FeedbackForm()

    return render(request, 'core/give_feedback.html', {'form': form, 'project': project})


def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')  # After successful signup, redirect to login
    else:
        form = CustomUserCreationForm()
    return render(request, 'core/signup.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, 'Logged in successfully!')
            if hasattr(user, 'role'):
                if user.role == 'student':
                    return redirect('my_projects')  # named URL for student dashboard
                elif user.role == 'teacher':
                    return redirect('review_projects')  # named URL for teacher dashboard
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'core/login.html')


@login_required
@user_passes_test(is_reviewer)
def my_feedbacks(request):
    feedbacks = Feedback.objects.filter(reviewer=request.user).select_related('project').order_by('-given_at')
    return render(request, 'core/my_feedbacks.html', {'feedbacks': feedbacks})


@login_required
def dashboard_view(request):
    total_projects = Project.objects.count()
    under_review = Project.objects.filter(status='under_review').count()
    approved = Project.objects.filter(status='approved').count()
    rejected = Project.objects.filter(status='rejected').count()

    context = {
        'total_projects': total_projects,
        'under_review': under_review,
        'approved': approved,
        'rejected': rejected,
    }
    return render(request, 'core/dashboard.html', context)