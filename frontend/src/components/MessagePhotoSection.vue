<script setup>
import { ref } from 'vue'
import axios from 'axios'

const props = defineProps({
  family: {
    type: Object,
    required: true
  }
})

const selectedParticipant = ref(null)
const messageContent = ref('')
const photoFile = ref(null)
const photoCaption = ref('')
const loading = ref(false)
const success = ref('')
const error = ref('')

const API_URL = 'http://localhost:8000/api'

const onFileChange = (event) => {
  photoFile.value = event.target.files[0]
}

const sendMessage = async () => {
  if (!selectedParticipant.value || !messageContent.value.trim()) {
    alert('Selecione um participante e escreva uma mensagem')
    return
  }

  loading.value = true
  error.value = ''
  success.value = ''

  try {
    await axios.post(`${API_URL}/messages/`, {
      participant: selectedParticipant.value,
      content: messageContent.value
    })

    success.value = 'Mensagem enviada com sucesso!'
    messageContent.value = ''
    setTimeout(() => success.value = '', 3000)
  } catch (err) {
    error.value = err.response?.data?.error || 'Erro ao enviar mensagem'
  } finally {
    loading.value = false
  }
}

const sendPhoto = async () => {
  if (!selectedParticipant.value || !photoFile.value) {
    alert('Selecione um participante e uma foto')
    return
  }

  loading.value = true
  error.value = ''
  success.value = ''

  const formData = new FormData()
  formData.append('participant', selectedParticipant.value)
  formData.append('image', photoFile.value)
  formData.append('caption', photoCaption.value)

  try {
    await axios.post(`${API_URL}/photos/`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })

    success.value = 'Foto enviada com sucesso!'
    photoFile.value = null
    photoCaption.value = ''
    document.getElementById('photo-input').value = ''
    setTimeout(() => success.value = '', 3000)
  } catch (err) {
    error.value = err.response?.data?.error || 'Erro ao enviar foto'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="message-photo-section">
    <div class="container">
      <h2>🎊 Deixe sua Mensagem e Compartilhe Fotos! 🎊</h2>
      <p class="welcome">Olá, família {{ family.name }}! Compartilhe suas mensagens e momentos especiais.</p>

      <div class="participant-selector">
        <label>Quem está enviando?</label>
        <select v-model="selectedParticipant" class="participant-select">
          <option :value="null">Selecione...</option>
          <option
            v-for="participant in family.participants.filter(p => p.will_attend)"
            :key="participant.id"
            :value="participant.id"
          >
            {{ participant.name }}
          </option>
        </select>
      </div>

      <div class="content-sections">
        <!-- Message Section -->
        <div class="section">
          <h3>✍️ Escrever Mensagem</h3>
          <textarea
            v-model="messageContent"
            placeholder="Escreva sua mensagem para o Marcos..."
            rows="5"
            class="message-textarea"
          ></textarea>
          <button
            @click="sendMessage"
            :disabled="loading || !selectedParticipant || !messageContent.trim()"
            class="send-button"
          >
            {{ loading ? 'Enviando...' : 'Enviar Mensagem' }}
          </button>
        </div>

        <!-- Photo Section -->
        <div class="section">
          <h3>📸 Enviar Foto</h3>
          <input
            id="photo-input"
            type="file"
            accept="image/*"
            @change="onFileChange"
            class="file-input"
          />
          <input
            v-model="photoCaption"
            type="text"
            placeholder="Legenda da foto (opcional)"
            class="caption-input"
          />
          <button
            @click="sendPhoto"
            :disabled="loading || !selectedParticipant || !photoFile"
            class="send-button"
          >
            {{ loading ? 'Enviando...' : 'Enviar Foto' }}
          </button>
        </div>
      </div>

      <p v-if="success" class="success">{{ success }}</p>
      <p v-if="error" class="error">{{ error }}</p>
    </div>
  </div>
</template>

<style scoped>
.message-photo-section {
  position: relative;
  z-index: 10;
  background: #1a1a1a;
  padding: 2rem;
  margin: 2rem auto;
  max-width: 1000px;
  border-radius: 15px;
  border: 1px solid #333;
}

.container {
  max-width: 900px;
  margin: 0 auto;
}

h2 {
  color: #ffd700;
  text-align: center;
  margin-bottom: 0.5rem;
  font-size: 2rem;
  font-weight: 600;
}

.welcome {
  text-align: center;
  color: #b0b0b0;
  margin-bottom: 2rem;
  font-size: 1.1rem;
}

.participant-selector {
  margin-bottom: 2rem;
}

.participant-selector label {
  display: block;
  margin-bottom: 0.5rem;
  color: #e0e0e0;
  font-weight: 600;
}

.participant-select {
  width: 100%;
  padding: 0.75rem;
  font-size: 1rem;
  border: 2px solid #333;
  border-radius: 8px;
  transition: all 0.3s;
  background: #000;
  color: #fff;
}

.participant-select:focus {
  outline: none;
  border-color: #ffd700;
}

.participant-select option {
  background: #000;
  color: #fff;
}

.content-sections {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
  margin-bottom: 1rem;
}

.section {
  background: #0a0a0a;
  padding: 1.5rem;
  border-radius: 10px;
  border: 1px solid #333;
}

h3 {
  color: #ffd700;
  margin-bottom: 1rem;
  font-size: 1.3rem;
  font-weight: 600;
}

.message-textarea {
  width: 100%;
  padding: 0.75rem;
  font-size: 1rem;
  border: 2px solid #333;
  border-radius: 8px;
  margin-bottom: 1rem;
  font-family: inherit;
  resize: vertical;
  background: #000;
  color: #fff;
}

.message-textarea:focus {
  outline: none;
  border-color: #ffd700;
}

.file-input {
  width: 100%;
  padding: 0.75rem;
  margin-bottom: 1rem;
  border: 2px dashed #333;
  border-radius: 8px;
  cursor: pointer;
  background: #000;
  color: #e0e0e0;
}

.file-input::file-selector-button {
  background: #ffd700;
  color: #000;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: 4px;
  cursor: pointer;
  font-weight: 600;
  margin-right: 1rem;
}

.caption-input {
  width: 100%;
  padding: 0.75rem;
  font-size: 1rem;
  border: 2px solid #333;
  border-radius: 8px;
  margin-bottom: 1rem;
  background: #000;
  color: #fff;
}

.caption-input:focus {
  outline: none;
  border-color: #ffd700;
}

.send-button {
  width: 100%;
  padding: 0.75rem;
  font-size: 1rem;
  font-weight: 600;
  color: #000;
  background: #ffd700;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s;
}

.send-button:hover:not(:disabled) {
  background: #ffed4e;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(255, 215, 0, 0.3);
}

.send-button:disabled {
  background: #555;
  color: #888;
  cursor: not-allowed;
}

.success {
  color: #4caf50;
  text-align: center;
  font-weight: 600;
  margin-top: 1rem;
}

.error {
  color: #ff6b6b;
  text-align: center;
  font-weight: 600;
  margin-top: 1rem;
}

@media (max-width: 768px) {
  .message-photo-section {
    padding: 1.5rem;
    margin: 1rem;
  }

  h2 {
    font-size: 1.5rem;
  }

  .content-sections {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 480px) {
  .message-photo-section {
    padding: 1rem;
    margin: 0.5rem;
  }

  h2 {
    font-size: 1.3rem;
  }

  .welcome {
    font-size: 1rem;
  }

  .section {
    padding: 1rem;
  }
}
</style>
