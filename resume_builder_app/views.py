from django.shortcuts import render

from rest_framework.generics import CreateAPIView, ListAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView
from rest_framework import authentication, permissions
from rest_framework.views import APIView
from rest_framework.response import Response

from rest_framework_simplejwt.authentication import JWTAuthentication

from resume_builder_app.serializers import UserSerializer, ProfileSerialier, EducationSerializer, SkillSerializer, InternshipSerializer, ProjectSerializer, LanguageSerializer, CertificationSerializer, ExperienceSerializer
from resume_builder_app.models import Profile, Education, Skills,Internship, Projects, Languages, Certifications, Experience
from resume_builder_app.permissions import IsOwner
from resume_builder_app.get_resume import generate_ai_resume
 

class RegisterView(CreateAPIView):

    serializer_class = UserSerializer

class ProfileCreateView(CreateAPIView, ListAPIView):

    serializer_class = ProfileSerialier

    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user = self.request.user)

    def get_queryset(self):
        return Profile.objects.filter(user = self.request.user)


class EducationCreatelistView(CreateAPIView, ListAPIView):

    serializer_class = EducationSerializer

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsOwner]

    def perform_create(self, serializer):
        serializer.save(user = self.request.user)

    def get_queryset(self):
        return Education.objects.filter(user = self.request.user)
    
class EducationRetirveupdatedeleteView(RetrieveAPIView,UpdateAPIView, DestroyAPIView):

    serializer_class = EducationSerializer

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsOwner]

    queryset = Education.objects.all()

class SkillCreateListView(CreateAPIView, ListAPIView):

    serializer_class = SkillSerializer

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsOwner]

    def perform_create(self, serializer):
        serializer.save(user = self.request.user)

    def get_queryset(self):
        return Skills.objects.filter(user = self.request.user)

class skillRetriveUpdateDeleteView(RetrieveAPIView, UpdateAPIView, DestroyAPIView):

    serializer_class = SkillSerializer

    queryset = Skills.objects.all()

    authentication_classes = [JWTAuthentication]

    permission_classes = [permissions.IsAuthenticated]


class SkillCreateListView(CreateAPIView, ListAPIView):

    serializer_class = SkillSerializer

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsOwner]

    def perform_create(self, serializer):
        serializer.save(user = self.request.user)

    def get_queryset(self):
        return Skills.objects.filter(user = self.request.user)

class InternshipCreateListView(CreateAPIView, ListAPIView):

    serializer_class = InternshipSerializer

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsOwner]

    def perform_create(self, serializer):
        serializer.save(user = self.request.user)

    def get_queryset(self):
        return Internship.objects.filter(user = self.request.user)
    
class InternshipRetriveUpdateDeleteView(RetrieveAPIView, UpdateAPIView, DestroyAPIView):

    serializer_class = InternshipSerializer

    queryset = Internship.objects.all()

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsOwner]

class ProjectCreateListView(CreateAPIView, ListAPIView):

    serializer_class = ProjectSerializer

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsOwner]

    def perform_create(self, serializer):
        serializer.save(user = self.request.user)

    def get_queryset(self):
        return Projects.objects.filter(user = self.request.user)
    
class ProjectRetriveUpdateDeleteView(RetrieveAPIView, UpdateAPIView, DestroyAPIView):

    serializer_class = ProjectSerializer

    queryset = Projects.objects.all()

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsOwner]

class LanguageCreateListView(CreateAPIView, ListAPIView):

    serializer_class = LanguageSerializer

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsOwner]

    def perform_create(self, serializer):
        serializer.save(user = self.request.user)

    def get_queryset(self):
        return Languages.objects.filter(user = self.request.user)
    
class LanguageRetriveUpdateDeleteView(RetrieveAPIView, UpdateAPIView, DestroyAPIView):

    serializer_class = LanguageSerializer

    queryset = Languages.objects.all()

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsOwner]

class CertificateCreateList(CreateAPIView, ListAPIView):

    serializer_class = CertificationSerializer

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsOwner]

    def perform_create(self, serializer):
        serializer.save(user = self.request.user)

    def get_queryset(self):
        return Certifications.objects.filter(user = self.request.user)
    
class CertificateRetriveUpdateDelete(RetrieveAPIView, UpdateAPIView, DestroyAPIView):

    serializer_class = CertificationSerializer

    queryset = Certifications.objects.all()

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsOwner]

class ExperienceCreateList(CreateAPIView, ListAPIView):

    serializer_class = ExperienceSerializer

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsOwner]

    def perform_create(self, serializer):
        serializer.save(user = self.request.user)

    def get_queryset(self):
        return Experience.objects.filter(user = self.request.user)
    
class ExperienceRetriveUpdateDelete(RetrieveAPIView, UpdateAPIView, DestroyAPIView):

    serializer_class = ExperienceSerializer

    queryset = Experience.objects.all()

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsOwner]

# 
class GetResume(APIView):

    authentication_classes = [JWTAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):

        user = self.request.user

        username = request.user.username

        email = request.user.email

        job_role = request.data.get("job_role")

        profile = Profile.objects.filter(user = user).first()

        profile_picture = profile.profile_picture if profile and profile.profile_picture else None

        github = profile.github if profile else None

        linkedin = profile.linkedin if profile else None

        education = Education.objects.filter(user = user)

        skills = Skills.objects.filter(user = user)

        internships = Internship.objects.filter(user = user)

        projects = Projects.objects.filter(user = user)

        languages = Languages.objects.filter(user = user)

        certifications = Certifications.objects.filter(user = user)

        experiences = Experience.objects.filter(user = user)

        data = {
            'username' : username,
            "job_role" : job_role,
            "email" : email,
            "github": github,
            "linkedin": linkedin,
            "profile": ProfileSerialier(profile).data if profile else None,
            "profile_picture": profile_picture,
            "education": EducationSerializer(education, many=True).data,
            "skills": SkillSerializer(skills, many=True).data,
            "internships": InternshipSerializer(internships, many=True).data,
            "projects": ProjectSerializer(projects, many=True).data,
            "languages": LanguageSerializer(languages, many=True).data,
            "certifications": CertificationSerializer(certifications, many=True).data,
            "experiences": ExperienceSerializer(experiences, many=True).data
        }

        result = generate_ai_resume(data)

        # print(result)

        return Response(data = result)






    

    