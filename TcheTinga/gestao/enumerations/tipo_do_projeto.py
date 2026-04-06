from django.db.models import TextChoices


class TipoDoProjeto(TextChoices):
    WEB = "Desenvolvimento Web", "Desenvolvimento Web"
    MOBILE = "Aplicativo de Celular", "Aplicativo de Celular"
    DESKTOP = '"Aplicação Desktop"', '"Aplicação Desktop"'
    API = "Web Service/API", "Web Service/API"
    LIBRARY = "Biblioteca/SDK", "Biblioteca/SDK"
    DATA_SCIENCE = "Projeto Ciência de Dados", "Projeto Ciência de Dados"
    AI = "Inteligência Artificial", "Inteligência Artificial"