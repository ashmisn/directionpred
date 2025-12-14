import React, { useEffect, useState } from 'react'
import mapboxgl from 'mapbox-gl'

mapboxgl.accessToken = process.env.REACT_APP_MAPBOX_TOKEN

export default function App(){
  const mapContainer = React.useRef(null)
  const [mapObj, setMapObj] = useState(null)
  const [location, setLocation] = useState({ name: '', lat: '', lon: '' })
  const [analysisData, setAnalysisData] = useState(null)
  const [loading, setLoading] = useState(false)

  useEffect(()=>{
    const map = new mapboxgl.Map({
      container: mapContainer.current,
      style: 'mapbox://styles/mapbox/streets-v12',
      center: [76.2711, 9.9312], // Kochi (example)
      zoom: 9
    })
    setMapObj(map)
    return ()=> map.remove()
  },[])

  const handleAnalyze = async () => {
    if (!location.name || !location.lat || !location.lon) return
    setLoading(true)
    try {
      const response = await fetch('http://localhost:8000/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name: location.name,
          lat: parseFloat(location.lat),
          lon: parseFloat(location.lon)
        })
      })
      const data = await response.json()
      setAnalysisData(data)
      // Add marker
      if (mapObj) {
        const marker = new mapboxgl.Marker({
          color: data.risk === 'High' ? 'red' : data.risk === 'Moderate' ? 'orange' : 'green'
        })
        .setLngLat([data.lon, data.lat])
        .setPopup(new mapboxgl.Popup().setHTML(`
          <h3>${data.location}</h3>
          <p>Rainfall: ${data.rainfall_mm} mm</p>
          <p>River Level: ${data.river_level} m</p>
          <p>Risk: ${data.risk}</p>
          <p>Confidence: ${data.confidence}</p>
        `))
        .addTo(mapObj)
        mapObj.flyTo({ center: [data.lon, data.lat], zoom: 12 })
      }
    } catch (error) {
      console.error('Error fetching data:', error)
    }
    setLoading(false)
  }

  return (
    <div style={{height: '100vh', display: 'flex'}}>
      <div style={{width: '300px', padding: '1rem', background: '#f0f0f0'}}>
        <h2>Disaster Analysis</h2>
        <input
          type="text"
          placeholder="Location Name"
          value={location.name}
          onChange={(e) => setLocation({...location, name: e.target.value})}
          style={{width: '100%', marginBottom: '0.5rem'}}
        />
        <input
          type="number"
          placeholder="Latitude"
          value={location.lat}
          onChange={(e) => setLocation({...location, lat: e.target.value})}
          style={{width: '100%', marginBottom: '0.5rem'}}
        />
        <input
          type="number"
          placeholder="Longitude"
          value={location.lon}
          onChange={(e) => setLocation({...location, lon: e.target.value})}
          style={{width: '100%', marginBottom: '0.5rem'}}
        />
        <button onClick={handleAnalyze} disabled={loading} style={{width: '100%'}}>
          {loading ? 'Analyzing...' : 'Analyze Location'}
        </button>
        {analysisData && (
          <div style={{marginTop: '1rem'}}>
            <h3>Analysis Result</h3>
            <p><strong>Location:</strong> {analysisData.location}</p>
            <p><strong>Rainfall:</strong> {analysisData.rainfall_mm} mm</p>
            <p><strong>River Level:</strong> {analysisData.river_level} m</p>
            <p><strong>Risk:</strong> {analysisData.risk}</p>
            <p><strong>Confidence:</strong> {analysisData.confidence}</p>
          </div>
        )}
      </div>
      <div ref={mapContainer} style={{flex: 1}} />
    </div>
  )
}