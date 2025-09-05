
from django.utils import timezone  # Correct import
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.db import models

# Create your models here.

# class sign_up1(AbstractBaseUser):
    
#     username=models.CharField(max_length=50,null=True)
#     email_id=models.CharField(max_length=50,null=True)
#     password=models.CharField(max_length=50)


class CustomUserManager(BaseUserManager):
    def create_user(self, username, email_id, password=None, **extra_fields):
        if not username:
            raise ValueError('The Username must be set')
        if not email_id:
            raise ValueError('The Email must be set')

        user = self.model(
            username=username,
            email_id=email_id,
            **extra_fields
        )
        user.set_password(password)  # Hash the password
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email_id, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(username, email_id, password, **extra_fields)

class sign_up1(AbstractBaseUser):
    username = models.CharField(max_length=50, unique=True, null=True)
    email_id = models.CharField(max_length=50, unique=True, null=True)
    password = models.CharField(max_length=128)  # Store hashed password
    is_staff        = models.BooleanField(default=False)
    is_active       = models.BooleanField(default=True)
    is_admin        = models.BooleanField(default=False)
    is_superuser    = models.BooleanField(default=False)

    objects = CustomUserManager()

    USERNAME_FIELD = 'username'  # Field used for authentication
    REQUIRED_FIELDS = ['email_id']  # Additional fields required for createsuperuser
    def has_module_perms(self, app_label):
        return self.is_staff

    def has_perm(self, perm, obj=None):
        return self.is_staff




from django.conf import settings


class Quiz(models.Model):
    title = models.CharField(max_length=255)
    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Question(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name="questions")
    text = models.TextField()

    def __str__(self):
        return self.text

class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="answers")
    text = models.CharField(max_length=255)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.text} ({'Correct' if self.is_correct else 'Incorrect'})"



class Choice(models.Model):
    question = models.ForeignKey(Question,related_name='choices', on_delete=models.CASCADE)
    text = models.CharField(max_length=200)
    is_correct = models.BooleanField(default=False)



from django.conf import settings
from django.db import models

class Attempt(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)  # Use AUTH_USER_MODEL
    quiz = models.ForeignKey('Quiz', on_delete=models.CASCADE)
    score = models.IntegerField()
    attempted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.quiz.title} - {self.score}"
class AttemptAnswer(models.Model):
    attempt = models.ForeignKey(Attempt, on_delete=models.CASCADE, related_name="answers")
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    selected_choice = models.ForeignKey(Choice, on_delete=models.CASCADE, null=True, blank=True)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.attempt.user.username} - {self.question.text} - {self.selected_choice.text if self.selected_choice else 'No Answer'}"


from django.utils import timezone
from django.db import models
from django.conf import settings

class Flashcard(models.Model):
    title = models.CharField(max_length=100, null=False, blank=False, default="Untitled Flashcard")

    purpose = models.TextField(null=True, blank=True)  # Optional purpose/description
    front = models.CharField(max_length=50, null=True)
    back = models.CharField(max_length=300,  null=True)
    created_at = models.DateTimeField(default=timezone.now)
    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return f"{self.title} - {self.front} - {self.back}"





