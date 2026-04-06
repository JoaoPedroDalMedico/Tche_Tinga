from django.db.models import TextChoices

class LinguagemProgramacao(TextChoices):
    PYTHON = "Python", "Python"
    JAVA = "Java", "Java"
    JS = "Javascript", "Javascript"
    CSHARP = "C#", "C#"
    CPLUS = "C++", "C++"
    C = "C", "C"
    PHP = "PHP", "PHP"
    DART = "Dart", "Dart"