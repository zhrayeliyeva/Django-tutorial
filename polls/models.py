import datetime
from django.db import models
from django.utils import timezone

class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date published")

    def __str__(self):
        return self.question_text

    def was_published_recently(self):
        # Son 1 gün içindədirsə True qaytarır
        return self.pub_date >= timezone.now() - datetime.timedelta(days=1)

    # Bu iki sətri əlavə edirik ki admin paneldə yaxşı görünsün
    was_published_recently.boolean = True                # admin-də ✔ / ✘ icon kimi göstər
    was_published_recently.short_description = "Published recently?"  # sütun başlığı

class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text