<script setup>
import { onMounted, onUnmounted } from 'vue'

const handleScroll = () => {
  const heroSection = document.querySelector('.hero-section')
  const scrollPosition = window.scrollY
  const windowHeight = window.innerHeight

  if (heroSection) {
    // Calcula a opacidade baseada no scroll (desaparece gradualmente)
    const opacity = Math.max(0, 1 - (scrollPosition / windowHeight))
    heroSection.style.opacity = opacity
  }
}

onMounted(() => {
  window.addEventListener('scroll', handleScroll)
})

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll)
})
</script>

<template>
  <div class="birthday-header">
    <div class="hero-section">
      <div class="image-wrapper">
        <img
          src="https://cdn.temfestinha.com/events/422574/bcabddc0-48bb-4cae-855f-0c8941b058bf.webp"
          alt="Marcos"
          class="birthday-photo"
        />
      </div>
    </div>

    <div class="title-section">
      <h1 class="hero-title">Aniversário do Marcos</h1>
      <p class="hero-subtitle">Venha celebrar conosco!</p>
    </div>

    <div class="content-section">
      <p class="welcome-text">
        Estamos muito felizes em celebrar mais um ano de vida do Marcos!
        Sua presença é muito importante para nós. Venha fazer parte deste momento especial
        e criar memórias inesquecíveis conosco.
      </p>

      <div class="event-info">
        <div class="info-card">
          <div class="info-icon">📅</div>
          <div class="info-content">
            <h3>Data</h3>
            <p>15 de Novembro de 2025</p>
          </div>
        </div>

        <div class="info-card">
          <div class="info-icon">🕐</div>
          <div class="info-content">
            <h3>Horário</h3>
            <p>18h00</p>
          </div>
        </div>

        <div class="info-card">
          <div class="info-icon">📍</div>
          <div class="info-content">
            <h3>Local</h3>
            <p>Rua das Flores, 123<br>Centro</p>
          </div>
        </div>
      </div>

      <div class="thank-you">
        <p>✨ Obrigado por fazer parte deste dia especial! ✨</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.birthday-header {
  background: #000;
  color: #fff;
}

.hero-section {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100vh;
  z-index: 0;
  will-change: opacity;
  transition: opacity 0.1s ease-out;
}

.image-wrapper {
  width: 100%;
  height: 100%;
}

.birthday-photo {
  width: 100%;
  height: 100%;
  object-fit: contain;
  object-position: center;
  background: #000;
}

.title-section {
  position: relative;
  z-index: 1;
  background: #000;
  padding: 2rem;
  text-align: center;
  margin-top: 100vh;
  border-top: 2px solid #ffd700;
}

.hero-title {
  font-size: 3rem;
  font-weight: 700;
  margin: 0 0 0.5rem 0;
  color: #ffd700;
  text-transform: uppercase;
  letter-spacing: 2px;
}

.hero-subtitle {
  font-size: 1.5rem;
  margin: 0;
  color: #e0e0e0;
  font-weight: 300;
}

.content-section {
  position: relative;
  z-index: 1;
  background: #000;
  max-width: 900px;
  margin: 0 auto;
  padding: 3rem 1.5rem;
}

.welcome-text {
  font-size: 1.1rem;
  line-height: 1.8;
  color: #e0e0e0;
  margin-bottom: 3rem;
  text-align: center;
}

.event-info {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
  margin-bottom: 3rem;
}

.info-card {
  background: #1a1a1a;
  border: 1px solid #333;
  border-radius: 12px;
  padding: 2rem 1.5rem;
  display: flex;
  align-items: center;
  gap: 1.5rem;
  transition: all 0.3s ease;
}

.info-card:hover {
  background: #222;
  border-color: #ffd700;
  transform: translateY(-5px);
}

.info-icon {
  font-size: 3rem;
  flex-shrink: 0;
}

.info-content h3 {
  margin: 0 0 0.5rem 0;
  font-size: 1.1rem;
  color: #ffd700;
  font-weight: 600;
}

.info-content p {
  margin: 0;
  color: #e0e0e0;
  line-height: 1.5;
  font-size: 0.95rem;
}

.thank-you {
  text-align: center;
  padding: 2rem;
  background: linear-gradient(135deg, #1a1a1a 0%, #2a2a2a 100%);
  border-radius: 12px;
  border: 1px solid #333;
}

.thank-you p {
  margin: 0;
  font-size: 1.3rem;
  color: #ffd700;
  font-weight: 500;
}

@media (max-width: 768px) {
  .hero-title {
    font-size: 2rem;
    letter-spacing: 1px;
  }

  .hero-subtitle {
    font-size: 1.2rem;
  }

  .title-section {
    padding: 1.5rem 1rem;
  }

  .content-section {
    padding: 2rem 1rem;
  }

  .welcome-text {
    font-size: 1rem;
  }

  .event-info {
    grid-template-columns: 1fr;
    gap: 1rem;
  }

  .info-card {
    padding: 1.5rem 1rem;
  }

  .info-icon {
    font-size: 2.5rem;
  }

  .thank-you p {
    font-size: 1.1rem;
  }
}

@media (max-width: 480px) {
  .hero-title {
    font-size: 1.5rem;
    letter-spacing: 0.5px;
  }

  .hero-subtitle {
    font-size: 1rem;
  }

  .title-section {
    padding: 1.5rem 1rem;
  }
}
</style>
