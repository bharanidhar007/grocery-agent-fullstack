const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000'

export async function processBasket(payload){
  const res = await fetch(`${API_BASE}/process_basket`,{
    method: 'POST',
    headers: {'Content-Type':'application/json'},
    body: JSON.stringify(payload)
  })
  if(!res.ok){
    const txt = await res.text()
    throw new Error(`API Error: ${res.status} ${txt}`)
  }
  return res.json()
}
