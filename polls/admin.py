from django.contrib import admin
from .models import Question, Choice

# Choice-ları Question səhifəsinin içində inline göstərmək üçün
class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3  # admin formunda default olaraq 3 boş sətir açır

# Admin paneldə Question necə görünsün?
class QuestionAdmin(admin.ModelAdmin):
    fieldsets = [
        (None, {"fields": ["question_text"]}),
        ("Date information", {"fields": ["pub_date"]}),
    ]
    inlines = [ChoiceInline]  # yuxarıdakı ChoiceInline buraya bağlanır
    list_display = ["question_text", "pub_date", "was_published_recently"]
    list_filter = ["pub_date"]
    search_fields = ["question_text"]

admin.site.register(Question, QuestionAdmin)