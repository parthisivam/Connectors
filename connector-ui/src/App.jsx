import React, { useState } from 'react'
import ConnectorConfig from './ConnectorConfig'

const CONNECTORS = [
  { id: 'github', name: 'GitHub' },
  { id: 'gitlab', name: 'GitLab' },
  { id: 'swagger', name: 'Swagger' },
  { id: 'lighthouse', name: 'Lighthouse' },
]

export default function App() {
  const [selected, setSelected] = useState(null)

  return (
    <div style={{ padding: 20, fontFamily: 'Arial' }}>
      <h2>Connectors</h2>
      <ul>
        {CONNECTORS.map(c => (
          <li key={c.id}>
            {c.name}{' '}
            <button onClick={() => setSelected(c)}>Configure</button>
          </li>
        ))}
      </ul>

      {selected && (
        <ConnectorConfig connector={selected} onClose={() => setSelected(null)} />
      )}
    </div>
  )
}
