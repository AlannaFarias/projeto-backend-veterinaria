from django.utils import timezone
from rest_framework import serializers

from .models import Pet

class PetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pet
        fields = ["id", "nome", "especie", "raca", "data_nascimento", "peso_kg", "vacinado", "criado_em",]
        read_only_fields = ["id", "criado_em"]


    