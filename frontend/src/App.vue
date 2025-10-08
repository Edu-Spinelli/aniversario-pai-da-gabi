<script setup>
import { ref } from 'vue'
import BirthdayHeader from './components/BirthdayHeader.vue'
import FamilyConfirmation from './components/FamilyConfirmation.vue'
import MessagePhotoSection from './components/MessagePhotoSection.vue'

const selectedFamily = ref(null)
const isConfirmed = ref(false)

const handleFamilySelected = (family) => {
  selectedFamily.value = family
  isConfirmed.value = family.is_confirmed
}
</script>

<template>
  <div class="app">
    <BirthdayHeader />

    <FamilyConfirmation
      v-if="!isConfirmed"
      @family-confirmed="handleFamilySelected"
    />

    <MessagePhotoSection
      v-if="isConfirmed"
      :family="selectedFamily"
    />
  </div>
</template>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
  background: #000;
  min-height: 100vh;
  color: #fff;
}

.app {
  min-height: 100vh;
  padding-bottom: 2rem;
}

/* Scrollbar customization */
::-webkit-scrollbar {
  width: 10px;
}

::-webkit-scrollbar-track {
  background: #1a1a1a;
}

::-webkit-scrollbar-thumb {
  background: #ffd700;
  border-radius: 5px;
}

::-webkit-scrollbar-thumb:hover {
  background: #ffed4e;
}
</style>
