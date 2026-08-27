<script setup>
import { ref } from 'vue'

const result = ref(null)
const loading = ref(false)

async function play(endpoint) {
  loading.value = true
  try {
    const res = await fetch(`http://localhost:8000${endpoint}`, {
      method: endpoint.includes('/config') ? 'GET' : 'POST'
    })
    result.value = await res.json()
  } catch (e) {
    result.value = { error: String(e) }
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <main class="shell">
    <header>
      <div>
        <p class="eyebrow">TELEGRAM MINI APP</p>
        <h1>Fair Gaming Demo</h1>
      </div>
      <div class="balance">Demo balance<br><strong>1,000</strong></div>
    </header>

    <section class="hero">
      <span>Transparent RNG</span>
      <h2>Choose a game</h2>
      <p>No forced losses. No synthetic players. Demo credits only.</p>
    </section>

    <section class="games">
      <button @click="play('/api/games/case')">Cases</button>
      <button @click="play('/api/games/mines/new?mines=3')">Mines</button>
      <button @click="play('/api/games/upgrade?multiplier=2')">Upgrade ×2</button>
      <button @click="play('/api/games/crash')">Crash</button>
    </section>

    <section class="output">
      <strong>Server response</strong>
      <pre>{{ loading ? 'Loading...' : JSON.stringify(result, null, 2) }}</pre>
    </section>
  </main>
</template>
