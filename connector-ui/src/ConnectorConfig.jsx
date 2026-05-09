import React, { useState } from 'react'
import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000/api'

export default function ConnectorConfig({ connector, onClose }) {
  const [name, setName] = useState(connector.name)
  const [apiUrl, setApiUrl] = useState('')
  const [token, setToken] = useState('')
  const [owner, setOwner] = useState('')
  const [message, setMessage] = useState(null)

  const payload = { connector_id: connector.id, name, config: { api_url: apiUrl, token, owner } }

  async function doTest() {
    setMessage(null)
    try {
      const res = await axios.post(`${API_BASE}/connectors/test`, payload)
      setMessage({ ok: true, text: 'Test connection succeeded' })
    } catch (err) {
      setMessage({ ok: false, text: err.response?.data?.detail || err.message })
    }
  }

  async function doVerifySave() {
    setMessage(null)
    try {
      const res = await axios.post(`${API_BASE}/connectors/verify_save`, payload)
      setMessage({ ok: true, text: 'Connector verified and saved' })
    } catch (err) {
      setMessage({ ok: false, text: err.response?.data?.detail || err.message })
    }
  }

  return (
    <div style={{ border: '1px solid #ddd', padding: 16, marginTop: 12 }}>
      <h3>Configure {connector.name}</h3>
      <div>
        <label>Name: <input value={name} onChange={e => setName(e.target.value)} /></label>
      </div>
      <div>
        <label>API URL: <input value={apiUrl} onChange={e => setApiUrl(e.target.value)} placeholder="https://api..." /></label>
      </div>
      <div>
        <label>Token / Password: <input value={token} onChange={e => setToken(e.target.value)} /></label>
      </div>
      <div>
        <label>Owner: <input value={owner} onChange={e => setOwner(e.target.value)} /></label>
      </div>
      <div style={{ marginTop: 8 }}>
        <button onClick={doTest}>Test Connection</button>{' '}
        <button onClick={doVerifySave}>Verify & Save</button>{' '}
        <button onClick={onClose}>Close</button>
      </div>
      {message && (
        <div style={{ marginTop: 8, color: message.ok ? 'green' : 'red' }}>{message.text}</div>
      )}
    </div>
  )
}
