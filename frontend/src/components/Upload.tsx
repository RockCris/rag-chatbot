import { useState } from 'react'
import axios from 'axios'

const api = axios.create({ baseURL: '/api' })

export default function Upload({ onReady }: { onReady: () => void }) {
  const [uploading, setUploading] = useState(false)
  const [message, setMessage] = useState('')

  const handleUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (!file) return

    setUploading(true)
    setMessage('')

    const form = new FormData()
    form.append('file', file)

    try {
      const res = await api.post('/upload', form)
      setMessage(`✅ ${res.data.message}`)
      onReady()
    } catch {
      setMessage('❌ Error al procesar el PDF')
    } finally {
      setUploading(false)
    }
  }

  const handleReset = async () => {
    try {
      await api.post('/reset')
      setMessage('🧹 Documentos eliminados')
      onReady()
    } catch {
      setMessage('❌ Error al resetear')
    }
  }

  return (
    <section className="upload-section">
      <label className="upload-btn">
        {uploading ? 'Procesando...' : '📎 Subir PDF'}
        <input type="file" accept=".pdf" onChange={handleUpload} hidden disabled={uploading} />
      </label>
      <button className="reset-btn" onClick={handleReset}>🗑️ Limpiar</button>
      {message && <p className="upload-msg">{message}</p>}
    </section>
  )
}
