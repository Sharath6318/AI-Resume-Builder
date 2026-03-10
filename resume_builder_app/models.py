from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    phone = models.CharField(max_length=15, unique=True)

class CommonInfo(models.Model):

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:

        abstract = True

class Profile(CommonInfo):

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")

    profile_picture = models.ImageField(upload_to="userprofilepicture", null=True, blank=True)

    location  = models.CharField(max_length=100)

    linkedin = models.URLField(blank=True, unique=True)

    github  = models.URLField(blank=True, unique=True)

class Education(CommonInfo):

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="educations")

    institution = models.CharField(max_length=200)

    degree = models.CharField(max_length=200)

    education_type = models.CharField(max_length=200)

    percentage = models.DecimalField(max_digits=5, decimal_places=2)

    passed_out_year = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.degree} - {self.institution}"

    class Meta:

        unique_together = ['user', 'institution', 'degree']

class Skills(CommonInfo):

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="skills")

    skill_name = models.CharField(max_length=200)

    SKILL_OPTIONS = (
        ('soft', 'soft'),
        ('technical', 'technical')
    )

    skill_type = models.CharField(max_length=100, choices=SKILL_OPTIONS, default="soft")

    def __str__(self):
        return self.skill_name

    class Meta:

        unique_together = ['user', 'skill_name']

        

class Internship(CommonInfo):

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="internships")

    company = models.CharField(max_length=200)

    role = models.CharField(max_length=200)

    start_date = models.DateField()

    end_date = models.DateField(null=True, blank=True)

    description = models.TextField()

    def __str__(self):
        return f'{self.company} - {self.role}'

    class Meta:

        unique_together = ['user', 'company', 'role']


class Projects(CommonInfo):

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="projects")

    project_title = models.CharField(max_length=200)

    technologies = models.CharField(max_length=300)

    description = models.TextField()

    github_link = models.URLField()

    def __str__(self):
        return self.project_title

    class Meta:

        unique_together = ['user', 'project_title']

        ordering = ['-created_at']


class Languages(CommonInfo):

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="languages")

    language_name = models.CharField(max_length=200)

    PROFICIENCY_CHOICES = (
        ('basic', 'Basic'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    )

    proficiency = models.CharField(max_length=20, choices=PROFICIENCY_CHOICES, default="basic")

    def __str__(self):
        return self.language_name

    class Meta:

        unique_together = ['user', 'language_name']



class Certifications(CommonInfo):

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="certifications")

    certification_name = models.CharField(max_length=200)

    organization = models.CharField(max_length=200)

    issued_date = models.DateField()

    def __str__(self):
        return f'{self.certification_name} - {self.organization}'

    class Meta:

        unique_together = ['user', 'certification_name', 'organization']

        ordering = ['-issued_date']


class Experience(CommonInfo):

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="experiences")

    job_role = models.CharField(max_length=200)

    start_date = models.DateField()

    end_date = models.DateField(null=True, blank=True)

    company_name = models.CharField(max_length=200)

    description = models.TextField()

    def __str__(self):
        return f"{self.job_role} - {self.company_name}"

    class Meta:

        unique_together = ['user', 'job_role', 'company_name', 'start_date']

        ordering = ['-start_date']
