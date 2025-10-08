<script setup>
import { ref, onMounted, computed } from 'vue'
import axios from 'axios'

const emit = defineEmits(['family-confirmed'])

const families = ref([])
const selectedFamilyId = ref(null)
const selectedFamily = ref(null)
const selectedParticipants = ref([])
const loading = ref(false)
const error = ref(null)
const dropdownOpen = ref(false)
const familyDropdownOpen = ref(false)

const API_URL = 'http://localhost:8000/api'

onMounted(async () => {
  try {
    const response = await axios.get(`${API_URL}/families/`)
    families.value = response.data
  } catch (err) {
    error.value = 'Erro ao carregar famílias'
    console.error(err)
  }
})

const onFamilySelect = (familyId) => {
  selectedFamilyId.value = familyId
  const family = families.value.find(f => f.id === familyId)
  selectedFamily.value = family
  selectedParticipants.value = []
  dropdownOpen.value = false
  familyDropdownOpen.value = false

  if (family && family.is_confirmed) {
    alert('Esta família já confirmou presença!')
    emit('family-confirmed', family)
  }
}

const toggleFamilyDropdown = () => {
  familyDropdownOpen.value = !familyDropdownOpen.value
}

const selectedFamilyText = computed(() => {
  return selectedFamily.value ? selectedFamily.value.name : 'Escolha uma família...'
})

const toggleParticipant = (participantId) => {
  const index = selectedParticipants.value.indexOf(participantId)
  if (index > -1) {
    selectedParticipants.value.splice(index, 1)
  } else {
    selectedParticipants.value.push(participantId)
  }
}

const selectedParticipantsText = computed(() => {
  if (selectedParticipants.value.length === 0) {
    return 'Selecione os participantes...'
  }
  const names = selectedFamily.value.participants
    .filter(p => selectedParticipants.value.includes(p.id))
    .map(p => p.name)
  return names.join(', ')
})

const toggleDropdown = () => {
  dropdownOpen.value = !dropdownOpen.value
}

const confirmPresence = async () => {
  if (selectedParticipants.value.length === 0) {
    alert('Selecione pelo menos um participante')
    return
  }

  loading.value = true
  error.value = null

  try {
    const response = await axios.post(
      `${API_URL}/families/${selectedFamilyId.value}/confirm/`,
      { participant_ids: selectedParticipants.value }
    )

    alert('Presença confirmada com sucesso!')
    emit('family-confirmed', response.data)
  } catch (err) {
    error.value = err.response?.data?.error || 'Erro ao confirmar presença'
    console.error(err)
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="confirmation-section">
    <div class="container">
      <h2>Confirme sua Presença</h2>
      <p class="subtitle">Selecione sua família e os membros que irão participar</p>

      <div class="form-group">
        <label>Selecione sua Família:</label>

        <div class="custom-dropdown family-dropdown">
          <div
            class="dropdown-header"
            @click="toggleFamilyDropdown"
            :class="{ active: familyDropdownOpen }"
          >
            <span class="dropdown-text">{{ selectedFamilyText }}</span>
            <span class="dropdown-arrow">{{ familyDropdownOpen ? '▲' : '▼' }}</span>
          </div>

          <div v-if="familyDropdownOpen" class="dropdown-list">
            <div
              v-for="family in families"
              :key="family.id"
              class="dropdown-item family-item"
              :class="{ selected: selectedFamilyId === family.id }"
              @click="onFamilySelect(family.id)"
            >
              <span class="family-icon">👨‍👩‍👧‍👦</span>
              <div class="family-info">
                <span class="family-name">{{ family.name }}</span>
                <span class="family-members">{{ family.participants.length }} membros</span>
              </div>
              <span v-if="family.is_confirmed" class="confirmed-badge">✓ Confirmado</span>
            </div>
          </div>
        </div>
      </div>

      <div v-if="selectedFamily && !selectedFamily.is_confirmed" class="participants-section">
        <h3>Quem vai participar?</h3>

        <div class="custom-dropdown">
          <div
            class="dropdown-header"
            @click="toggleDropdown"
            :class="{ active: dropdownOpen }"
          >
            <span class="dropdown-text">{{ selectedParticipantsText }}</span>
            <span class="dropdown-arrow">{{ dropdownOpen ? '▲' : '▼' }}</span>
          </div>

          <div v-if="dropdownOpen" class="dropdown-list">
            <div
              v-for="participant in selectedFamily.participants"
              :key="participant.id"
              class="dropdown-item"
              :class="{ selected: selectedParticipants.includes(participant.id) }"
              @click="toggleParticipant(participant.id)"
            >
              <span class="checkbox-custom">
                <span v-if="selectedParticipants.includes(participant.id)" class="checkmark">✓</span>
              </span>
              <span>{{ participant.name }}</span>
            </div>
          </div>
        </div>

        <button
          @click="confirmPresence"
          :disabled="loading || selectedParticipants.length === 0"
          class="confirm-button"
        >
          {{ loading ? 'Confirmando...' : 'Confirmar Presença' }}
        </button>

        <p v-if="error" class="error">{{ error }}</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.confirmation-section {
  position: relative;
  z-index: 10;
  background: #1a1a1a;
  padding: 2rem;
  margin: 2rem auto;
  max-width: 800px;
  border-radius: 15px;
  border: 1px solid #333;
}

.container {
  max-width: 600px;
  margin: 0 auto;
}

h2 {
  color: #ffd700;
  text-align: center;
  margin-bottom: 0.5rem;
  font-size: 2rem;
  font-weight: 600;
}

.subtitle {
  text-align: center;
  color: #b0b0b0;
  margin-bottom: 2rem;
}

.form-group {
  margin-bottom: 2rem;
}

label {
  display: block;
  margin-bottom: 0.5rem;
  color: #e0e0e0;
  font-weight: 600;
}

.family-dropdown .dropdown-list {
  max-height: 400px;
}

.family-item {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem;
}

.family-icon {
  font-size: 2rem;
  flex-shrink: 0;
}

.family-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.family-name {
  font-weight: 600;
  color: #e0e0e0;
}

.family-members {
  font-size: 0.85rem;
  color: #888;
}

.family-item.selected .family-name {
  color: #ffd700;
}

.confirmed-badge {
  padding: 0.25rem 0.75rem;
  background: #4caf50;
  color: #fff;
  border-radius: 12px;
  font-size: 0.75rem;
  font-weight: 600;
  flex-shrink: 0;
}

.participants-section {
  margin-top: 2rem;
}

h3 {
  color: #ffd700;
  margin-bottom: 1rem;
  font-weight: 600;
}

.custom-dropdown {
  position: relative;
  margin-bottom: 1.5rem;
}

.dropdown-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem;
  background: #0a0a0a;
  border: 2px solid #333;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s;
  color: #e0e0e0;
}

.dropdown-header:hover {
  border-color: #ffd700;
  background: #1a1a1a;
}

.dropdown-header.active {
  border-color: #ffd700;
  border-bottom-left-radius: 0;
  border-bottom-right-radius: 0;
}

.dropdown-text {
  flex: 1;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.dropdown-arrow {
  margin-left: 1rem;
  color: #ffd700;
  font-size: 0.8rem;
}

.dropdown-list {
  position: absolute;
  top: 100%;
  left: 0;
  right: 0;
  background: #0a0a0a;
  border: 2px solid #ffd700;
  border-top: none;
  border-bottom-left-radius: 8px;
  border-bottom-right-radius: 8px;
  max-height: 300px;
  overflow-y: auto;
  z-index: 10;
  box-shadow: 0 4px 12px rgba(255, 215, 0, 0.2);
}

.dropdown-item {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem;
  cursor: pointer;
  transition: all 0.3s;
  color: #e0e0e0;
  border-bottom: 1px solid #222;
}

.dropdown-item:last-child {
  border-bottom: none;
}

.dropdown-item:hover {
  background: #1a1a1a;
}

.dropdown-item.selected {
  background: #2a2a2a;
  color: #ffd700;
}

.checkbox-custom {
  width: 24px;
  height: 24px;
  border: 2px solid #333;
  border-radius: 4px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  background: #000;
  transition: all 0.3s;
}

.dropdown-item.selected .checkbox-custom {
  border-color: #ffd700;
  background: #ffd700;
}

.checkmark {
  color: #000;
  font-weight: bold;
  font-size: 1.2rem;
}

.confirm-button {
  width: 100%;
  padding: 1rem;
  font-size: 1.1rem;
  font-weight: 600;
  color: #000;
  background: #ffd700;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s;
}

.confirm-button:hover:not(:disabled) {
  background: #ffed4e;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(255, 215, 0, 0.3);
}

.confirm-button:disabled {
  background: #555;
  color: #888;
  cursor: not-allowed;
}

.error {
  color: #ff6b6b;
  margin-top: 1rem;
  text-align: center;
}

@media (max-width: 768px) {
  .confirmation-section {
    padding: 1.5rem;
    margin: 1rem;
  }

  h2 {
    font-size: 1.5rem;
  }

  .participant-item {
    padding: 0.75rem;
  }
}

@media (max-width: 480px) {
  .confirmation-section {
    padding: 1rem;
    margin: 0.5rem;
  }

  h2 {
    font-size: 1.3rem;
  }

  .subtitle {
    font-size: 0.9rem;
  }
}
</style>
