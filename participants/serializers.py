from rest_framework import serializers
from .models import Family, Participant


class ParticipantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Participant
        fields = ['id', 'name', 'email', 'phone', 'will_attend']


class FamilySerializer(serializers.ModelSerializer):
    participants = ParticipantSerializer(many=True, read_only=True)

    class Meta:
        model = Family
        fields = ['id', 'name', 'is_confirmed', 'confirmed_at', 'participants']
        read_only_fields = ['confirmed_at']


class FamilyConfirmSerializer(serializers.Serializer):
    participant_ids = serializers.ListField(
        child=serializers.IntegerField(),
        help_text="IDs dos participantes que vão comparecer"
    )
