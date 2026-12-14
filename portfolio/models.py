from django.db import models


# Create your models here.
class Project(models.Model):
    STATUS_CHOICES = [
        ("Live Demo", "Live Demo"),
        ("In Development", "In Development"),
        ("Completed", "Completed"),
        ("portfolio", "portfolio"),
    ]

    title = models.CharField(max_length=100)
    subtitle = models.CharField(
        max_length=150,
        blank=True,
        help_text="e.g., AI-Powered Personal Introduction Generator",
    )
    category = models.CharField(
        max_length=50, help_text="e.g., Web App, AI/ Bot, Networking"
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Complete")
    description = models.TextField()
    tech_stack = models.CharField(
        max_length=200, help_text="Comma-separated, e.g., Python, Django, SQL"
    )
    github_url = models.URLField(blank=True, null=True)
    live_url = models.URLField(blank=True, null=True)
    is_featured = models.BooleanField(
        default=False, help_text="Applies the wide featured card styling"
    )
    order = models.PositiveBigIntegerField(
        default=0, help_text="Lower numbers show first"
    )

    class Meta:
        ordering = ["order", "-id"]

    def tech_list(self):
        return [tech.strip() for tech in self.tech_stack.split(",") if tech.strip()]

    def __str__(self):
        return self.title


class SkillCategory(models.Model):
    name = models.CharField(max_length=100, help_text="e.g., Backend & Databases")
    skills = models.CharField(
        max_length=300, help_text="Comma-separated, e.g., Python, Django, MySQL"
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "Skill Categories"

    def skill_list(self):
        return [s.strip() for s in self.skills.split(",") if s.strip()]

    def __str__(self):
        return self.name


class Experience(models.Model):
    role = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    duration = models.CharField(max_length=50, help_text="e.g., Jan 2026 - Present")
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.role} at {self.company}"


class Certification(models.Model):
    title = models.CharField(max_length=150)
    issuer = models.CharField(max_length=100, help_text="e.g., Cisco, Test IO")
    date_earned = models.CharField(max_length=50)
    credential_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return f"{self.title} ({self.issuer})"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=1509, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} ({self.email})"
