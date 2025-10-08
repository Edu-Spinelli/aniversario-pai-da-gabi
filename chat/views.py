from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Message, Photo
from .serializers import MessageSerializer, PhotoSerializer
from participants.models import Family


class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer

    def create(self, request, *args, **kwargs):
        participant_id = request.data.get('participant')

        # Verificar se a família do participante está confirmada
        try:
            from participants.models import Participant
            participant = Participant.objects.get(id=participant_id)
            if not participant.family.is_confirmed:
                return Response(
                    {'error': 'A família precisa confirmar presença antes de enviar mensagens'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        except Participant.DoesNotExist:
            return Response(
                {'error': 'Participante não encontrado'},
                status=status.HTTP_404_NOT_FOUND
            )

        return super().create(request, *args, **kwargs)


class PhotoViewSet(viewsets.ModelViewSet):
    queryset = Photo.objects.all()
    serializer_class = PhotoSerializer

    def create(self, request, *args, **kwargs):
        participant_id = request.data.get('participant')

        # Verificar se a família do participante está confirmada
        try:
            from participants.models import Participant
            participant = Participant.objects.get(id=participant_id)
            if not participant.family.is_confirmed:
                return Response(
                    {'error': 'A família precisa confirmar presença antes de enviar fotos'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        except Participant.DoesNotExist:
            return Response(
                {'error': 'Participante não encontrado'},
                status=status.HTTP_404_NOT_FOUND
            )

        return super().create(request, *args, **kwargs)
