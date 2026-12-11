import { useState } from 'react';
import { bookings, check, clock } from './contract';
import './campus.css';

export default function App() {
  const [start, setStart] = useState('11:30');
  const [duration, setDuration] = useState('60');
  const [now, setNow] = useState('09:00');
  const [blocked, setBlocked] = useState(false);
  const result = check(start, duration, blocked, now);
  const invalid = ['invalid_time','past_time','too_long'].includes(result.reasonCode);

  return <article className="campus">
    <header>SMART CAMPUS <span>Availability checker</span></header>
    <h1><select aria-label="Room"><option>Room A-101</option></select></h1>
    <p>Check a same-day interval. No reservation is created.</p>
    <div className="panels">
      <section>
        <h2>Your request</h2>
        <label>Start time<input name="start" type="time" value={start} onChange={e=>setStart(e.target.value)} /></label>
        <label>Duration in minutes<input name="durationMinutes" inputMode="numeric" value={duration} onChange={e=>setDuration(e.target.value)} /></label>
        <label>Current time<input name="now" type="time" value={now} onChange={e=>setNow(e.target.value)} /></label>
        <label><input name="roomBlocked" type="checkbox" checked={blocked} onChange={e=>setBlocked(e.target.checked)} /> Room blocked</label>
      </section>
      <div>
        <section role="status" className={result.isAvailable ? 'free' : 'busy'}>
          <h2>{result.isAvailable ? 'Available' : invalid ? 'Check your input' : 'Unavailable'}</h2>
          <p>{result.message}</p><code>{result.reasonCode}</code>
        </section>
        <section><h2>Existing bookings</h2>
          {bookings.map(b=><div className="slot" key={b.id}><b>{b.id}</b>{clock(b.start)} – {clock(b.end)}</div>)}
        </section>
      </div>
    </div>
  </article>;
}
