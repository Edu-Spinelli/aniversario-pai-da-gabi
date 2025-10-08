from django.contrib import admin
from .models import Family, Participant


class ParticipantInline(admin.TabularInline):
    model = Participant
    extra = 1
    fields = ('name', 'email', 'phone', 'will_attend')


@admin.register(Family)
class FamilyAdmin(admin.ModelAdmin):
    list_display = ('name', 'get_members_count', 'is_confirmed', 'confirmed_at', 'created_at')
    list_filter = ('is_confirmed', 'created_at')
    search_fields = ('name',)
    readonly_fields = ('created_at', 'updated_at', 'confirmed_at')
    inlines = [ParticipantInline]

    def get_members_count(self, obj):
        return obj.get_total_members()
    get_members_count.short_description = 'Total de Membros'


@admin.register(Participant)
class ParticipantAdmin(admin.ModelAdmin):
    list_display = ('name', 'family', 'email', 'phone', 'will_attend', 'created_at')
    list_filter = ('will_attend', 'family', 'created_at')
    search_fields = ('name', 'email', 'phone', 'family__name')
    readonly_fields = ('created_at', 'updated_at')
