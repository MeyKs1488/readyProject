import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    host: true, 
    port: 5173,
    strictPort: true, // Додаємо, щоб порт не стрибав
    allowedHosts: [
      'all',
      'flawy-noritic-ladonna.ngrok-free.dev', // Твій конкретний хост
      '.ngrok-free.dev' // Всі піддомени ngrok
    ],
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, '')
      }
    }
  }
})