from rest_framework import serializers
from .models import Message, Photo
from participants.serializers import ParticipantSerializer


class MessageSerializer(serializers.ModelSerializer):
    participant_name = serializers.CharField(source='participant.name', read_only=True)
    family_name = serializers.CharField(source='participant.family.name', read_only=True)

    class Meta:
        model = Message
        fields = ['id', 'participant', 'participant_name', 'family_name', 'content', 'created_at']
        read_only_fields = ['created_at']


class PhotoSerializer(serializers.ModelSerializer):
    participant_name = serializers.CharField(source='participant.name', read_only=True)
    family_name = serializers.CharField(source='participant.family.name', read_only=True)

    class Meta:
        model = Photo
        fields = ['id', 'participant', 'participant_name', 'family_name', 'image', 'caption', 'created_at']
        read_only_fields = ['created_at']
