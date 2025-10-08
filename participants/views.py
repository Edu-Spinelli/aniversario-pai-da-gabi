from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from .models import Family, Participant
from .serializers import FamilySerializer, ParticipantSerializer, FamilyConfirmSerializer


class FamilyViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Family.objects.all()
    serializer_class = FamilySerializer

    @action(detail=True, methods=['post'])
    def confirm(self, request, pk=None):
        family = self.get_object()

        if family.is_confirmed:
            return Response(
                {'error': 'Esta família já confirmou presença'},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = FamilyConfirmSerializer(data=request.data)
        if serializer.is_valid():
            participant_ids = serializer.validated_data['participant_ids']

            # Atualizar participantes
            family.participants.update(will_attend=False)
            family.participants.filter(id__in=participant_ids).update(will_attend=True)

            # Marcar família como confirmada
            family.is_confirmed = True
            family.confirmed_at = timezone.now()
            family.save()

            return Response(
                FamilySerializer(family).data,
                status=status.HTTP_200_OK
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
