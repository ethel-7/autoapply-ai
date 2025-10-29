/*
Simple React dashboard for AutoApply AI.
Provides inputs for resume and job description, buttons to score and apply,
and shows task status and screenshot preview.
*/
import React, { useState } from 'react'
import { applyTask, getTaskStatus, scoreMatch } from './api'
import './index.css'

export default function App(){
  const [resume, setResume] = useState('')
  const [jobDesc, setJobDesc] = useState('')
  const [name, setName] = useState('Natnael Sintayehu')
  const [email, setEmail] = useState('natnael@example.com')
  const [taskId, setTaskId] = useState(null)
  const [status, setStatus] = useState(null)
  const [screenshotUrl, setScreenshotUrl] = useState(null)
  const [score, setScore] = useState(null)

  async function handleScore(){
    const res = await scoreMatch({ resume_text: resume, job_description: jobDesc })
    setScore(res.score)
  }

  async function handleApply(){
    const res = await applyTask({ candidate_name: name, candidate_email: email, resume_text: resume, job_description: jobDesc })
    setTaskId(res.task_id)
    setStatus(res.status)
    // poll status
    const interval = setInterval(async ()=>{
      const s = await getTaskStatus(res.task_id)
      setStatus(s.status)
      if(s.screenshot){
        // fetch via backend static path
        setScreenshotUrl(window.location.origin.replace(':3000', ':8000') + s.screenshot)
      }
      if(s.status === 'done' || s.status === 'error'){
        clearInterval(interval)
      }
    }, 2000)
  }

  return (
    <div className="container">
      <h1>AutoApply AI — Demo</h1>

      <section>
        <label>Name</label>
        <input value={name} onChange={e=>setName(e.target.value)} />

        <label>Email</label>
        <input value={email} onChange={e=>setEmail(e.target.value)} />

        <label>Resume</label>
        <textarea value={resume} onChange={e=>setResume(e.target.value)} rows={8}></textarea>

        <label>Job description</label>
        <textarea value={jobDesc} onChange={e=>setJobDesc(e.target.value)} rows={6}></textarea>

        <div className="buttons">
          <button onClick={handleScore}>Score Match</button>
          <button onClick={handleApply}>Swipe to Apply</button>
        </div>

        {score !== null && <div className="score">Match score: {score.toFixed(3)}</div>}

        <div className="status">Task: {taskId || '—'} — Status: {status || '—'}</div>

        {screenshotUrl && (
          <div className="screenshot">
            <h3>Screenshot</h3>
            <img src={screenshotUrl} alt="screenshot" style={{maxWidth: '100%'}} />
          </div>
        )}
      </section>

      <footer>
        <small>Using mock job site only — safe for demo.</small>
      </footer>
    </div>
  )
}
