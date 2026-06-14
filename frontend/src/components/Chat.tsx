import { useState, useRef, useEffect } from 'react'
import axios from 'axios'

const api = axios.create({ baseURL: '/api' })

interface Message {
  role: 'user' | 'bot'
  text: string
}

export default function Chat({ ready }: { ready: boolean }) {
  const [messages, setMessages] = useState<Message[]>([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const bottomRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  const send = async () => {
    if (!input.trim() || loading) return

    const question = input.trim()
    setInput('')
    setMessages(prev => [...prev, { role: 'user', text: question }])
    setLoading(true)

    try {
      const res = await api.post('/query', { question })
      setMessages(prev => [...prev, { role: 'bot', text: res.data.answer }])
    } catch {
      setMessages(prev => [...prev, { role: 'bot', text: '❌ Error al consultar. ¿Subiste un PDF primero?' }])
    } finally {
      setLoading(false)
    }
  }

  return (
    <section className="chat-section">
      <div className="messages">
        {messages.length === 0 && (
          <p className="placeholder">Subí un PDF y hacé una pregunta sobre su contenido</p>
        )}
        {messages.map((m, i) => (
          <div key={i} className={`message ${m.role}`}>
            <strong>{m.role === 'user' ? 'Tú' : 'Bot'}:</strong>
            <p>{m.text}</p>
          </div>
        ))}
        {loading && <div className="message bot"><p>🤔 Pensando...</p></div>}
        <div ref={bottomRef} />
      </div>
      <div className="input-row">
        <input
          value={input}
          onChange={e => setInput(e.target.value)}
          onKeyDown={e => e.key === 'Enter' && send()}
          placeholder={ready ? 'Escribí tu pregunta...' : 'Primero subí un PDF'}
          disabled={!ready || loading}
        />
        <button onClick={send} disabled={!ready || loading}>Enviar</button>
      </div>
    </section>
  )
}
