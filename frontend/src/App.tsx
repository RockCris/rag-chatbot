import { useState } from 'react'
import Upload from './components/Upload'
import Chat from './components/Chat'

export default function App() {
  const [ready, setReady] = useState(false)

  return (
    <div className="app">
      <header className="header">
        <h1>📄 RAG Chatbot</h1>
        <p>Subí documentos PDF y consultalos con IA</p>
      </header>
      <main className="main">
        <Upload onReady={() => setReady(true)} />
        <Chat ready={ready} />
      </main>
    </div>
  )
}
