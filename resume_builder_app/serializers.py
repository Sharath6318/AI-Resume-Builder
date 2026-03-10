from rest_framework import serializers

from resume_builder_app.models import User, Profile, Education, Skills, Internship, Projects, Languages, Certifications, Experience

class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = ['id','username', 'email', 'phone', 'password']

        extra_kwargs = {
            'password' : {'write_only' : True}
        }

    def create(self, validated_data):

        return User.objects.create_user(**validated_data)
    

class ProfileSerialier(serializers.ModelSerializer):

    class Meta:

        model = Profile

        fields = "__all__"

        read_only_fields = ['id', 'user']

class EducationSerializer(serializers.ModelSerializer):

    class Meta:

        model = Education

        fields = "__all__"

        read_only_fields = ['id', 'user']

class SkillSerializer(serializers.ModelSerializer):

    class Meta:

        model = Skills

        fields = "__all__"

        read_only_fields = ['id', 'user']

class InternshipSerializer(serializers.ModelSerializer):

    class Meta:

        model = Internship

        fields = "__all__"

        read_only_fields = ['id', 'user']

class ProjectSerializer(serializers.ModelSerializer):

    class Meta:

        model = Projects

        fields = "__all__"

        read_only_fields = ['id', 'user']

class LanguageSerializer(serializers.ModelSerializer):

    class Meta:

        model = Languages

        fields = "__all__"

        read_only_fields = ['id', 'user']

class CertificationSerializer(serializers.ModelSerializer):

    class Meta:

        model = Certifications

        fields = "__all__"

        read_only_fields = ['id', 'user']

class ExperienceSerializer(serializers.ModelSerializer):

    class Meta:

        model = Experience

        fields = "__all__"

        read_only_fields = ['id', 'user']
