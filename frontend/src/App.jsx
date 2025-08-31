import React, {useState} from 'react'
import { processBasket } from './api'

export default function App(){
  const [itemsText, setItemsText] = useState('bananas, milk, eggs')
  const [zip, setZip] = useState('02139')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)

  async function submit(){
    setLoading(true)
    const items = itemsText.split(',').map(s => ({name: s.trim(), qty:1})).filter(x=>x.name)
    try{
      const res = await processBasket({zip_code: zip, items})
      setResult(res)
    }catch(e){
      setResult({error: String(e)})
    }finally{
      setLoading(false)
    }
  }

  return (
    <div className="container">
      <h1>Grocery Agent — MVP</h1>
      <p>Enter comma-separated items:</p>
      <textarea value={itemsText} onChange={e=>setItemsText(e.target.value)} rows={3} />
      <div className="row">
        <input value={zip} onChange={e=>setZip(e.target.value)} placeholder="ZIP code" />
        <button onClick={submit} disabled={loading}>{loading? 'Processing...' : 'Optimize Basket'}</button>
      </div>
      <pre className="result">{result ? JSON.stringify(result, null, 2) : 'No result yet'}</pre>
    </div>
  )
}
