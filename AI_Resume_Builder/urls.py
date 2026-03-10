"""
URL configuration for AI_Resume_Builder project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from resume_builder_app import views

from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/',views.RegisterView.as_view()),
    path('token/',TokenObtainPairView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),
    path('profile/', views.ProfileCreateView.as_view()),
    path('education/',views.EducationCreatelistView.as_view()),
    path('education/<int:pk>/',views.EducationRetirveupdatedeleteView.as_view()),
    path('skill/',views.SkillCreateListView.as_view()),
    path('skill/<int:pk>/',views.skillRetriveUpdateDeleteView.as_view()),
    path('internship/',views.InternshipCreateListView.as_view()),
    path('internship/<int:pk>/',views.InternshipRetriveUpdateDeleteView.as_view()),
    path('projects/',views.ProjectCreateListView.as_view()),
    path('projects/<int:pk>/',views.ProjectRetriveUpdateDeleteView.as_view()),
    path('language/',views.LanguageCreateListView.as_view()),
    path('language/<int:pk>/',views.LanguageRetriveUpdateDeleteView.as_view()),
    path('certificate/',views.CertificateCreateList.as_view()),
    path('certificate/<int:pk>/',views.CertificateRetriveUpdateDelete.as_view()),
    path('experience/',views.ExperienceCreateList.as_view()),
    path('experience/<int:pk>/',views.ExperienceRetriveUpdateDelete.as_view()),
    path('resume/', views.GetResume.as_view()),
]
