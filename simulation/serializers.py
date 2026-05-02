from rest_framework import serializers
from .models import Simulation

class SimulationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Simulation
        fields = '__all__'

    def validate_size(self, value):
        if value < 20 or value > 200:
            raise serializers.ValidationError("Error en tamano")
        return value