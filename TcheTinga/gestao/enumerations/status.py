from django.db.models import TextField, TextChoices


class Status(TextChoices):
    PEDINDG = "Pendente", "Pendente"
    DOING = "Em andamento", "Em andamento"
    DONE = "Concluído", "Concluído"
    BLOCKED = "Bloqueado", "Bloqueado"
    DELAYEAD = "Atrasado", "Atrasado"