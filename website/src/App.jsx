
import { useState } from 'react'
import { siApple } from 'simple-icons'
import {
  LayoutDashboard, Shield, Settings, Download, Lock, Camera,
  Hand, Footprints, SlidersHorizontal, Pause, Play, ChevronDown,
  CheckCircle2, X, Laptop, ShieldCheck, Mail, BookOpen
} from 'lucide-react'

import vanishLogo from './assets/WhatsApp Image 2026-12-29 at 9.37.34 PM.jpeg'
import './App.css'

const navItems = [
  { id: 'Dashboard', icon: LayoutDashboard },
  { id: 'Protection', icon: Shield },
  { id: 'Settings', icon: Settings },
  { id: 'Downloads', icon: Download },
]

function App() {
  const [page, setPage] = useState('Dashboard')
  const [leaveLock, setLeaveLock] = useState(true)
  const [fistLock, setFistLock] = useState(false)
  const [startup, setStartup] = useState(true)
  const [notifications, setNotifications] = useState(false)
  const [sensitivity, setSensitivity] = useState(65)
  const [camera, setCamera] = useState('Built-in Camera')
  const [pauseOpen, setPauseOpen] = useState(false)
  const [paused, setPaused] = useState(false)
  const [modal, setModal] = useState('')

  const protectedNow = !paused && (leaveLock || fistLock)

  const pauseProtection = (duration) => {
    setPaused(duration !== 'Resume Protection')
    setPauseOpen(false)
    if (duration === 'Resume Protection') setPaused(false)
  }

  const Toggle = ({ checked, onChange }) => (
    <button
      className={`toggle ${checked ? 'active' : ''}`}
      onClick={() => onChange(!checked)}
      role="switch"
      aria-checked={checked}
      aria-label="Toggle setting"
    >
      <span />
    </button>
  )

  const Header = ({ title, subtitle }) => (
    <div className="page-header">
      <div>
        <span className="eyebrow">SECURITY CENTER</span>
        <h1>{title}</h1>
        <p>{subtitle}</p>
      </div>
      <span className="monitoring">
        <Lock size={14} /> Local monitoring
      </span>
    </div>
  )

  // Protection status card
  const StatusCard = () => (
    <section className="status-card glass">
      <div className="status-content">
        <span className="eyebrow">
          <span className={`status-dot ${protectedNow ? 'green' : ''}`} />
          {paused
            ? 'PROTECTION PAUSED'
            : protectedNow
              ? 'PROTECTION ACTIVE'
              : 'PROTECTION OFF'}
        </span>

        <h2>
          {paused
            ? 'Protection is paused.'
            : protectedNow
              ? "You're protected."
              : 'Protection is off.'}
        </h2>

        <p>
          {paused
            ? 'Your computer is temporarily not being monitored.'
            : 'VanishLock is watching for enabled lock triggers.'}
        </p>

        <div className="pause-wrap">
          <button
            className="small-button"
            onClick={() => setPauseOpen(!pauseOpen)}
          >
            {paused ? <Play size={14} /> : <Pause size={14} />}
            {paused ? 'Protection paused' : 'Pause protection'}
            <ChevronDown size={14} />
          </button>

          {pauseOpen && (
            <div className="dropdown pause-dropdown">
              {['5 min', '15 min', '1 hour', 'Resume Protection'].map(item => (
                <button
                  key={item}
                  onClick={() => pauseProtection(item)}
                >
                  {item}
                </button>
              ))}
            </div>
          )}
        </div>
      </div>

      <div className="status-visual protection-status-visual">
        <div className="orbit orbit-one" />
        <div className="orbit orbit-two" />
        <div className="shield-circle">
          <img
            src={vanishLogo}
            alt="VanishLock Logo"
            className="vanish-logo protection-status-logo"
          />
        </div>
      </div>
    </section>
  )

  // Security triggers
  const TriggerCard = () => (
    <section className="panel glass">
      <div className="panel-heading">
        <span className="panel-icon"><Shield size={19} /></span>
        <h3>Security triggers</h3>
      </div>

      <p className="muted">
        Turn each lock trigger on or off independently.
      </p>

      <div className="setting-row">
        <span className="row-icon"><Footprints size={19} /></span>
        <div className="row-copy">
          <strong>Lock when you leave</strong>
          <p>Locks immediately when you step away from this computer.</p>
        </div>
        <span className="toggle-label">{leaveLock ? 'On' : 'Off'}</span>
        <Toggle checked={leaveLock} onChange={setLeaveLock} />
      </div>

      <div className="setting-row">
        <span className="row-icon"><Hand size={19} /></span>
        <div className="row-copy">
          <strong>Lock with a right-hand fist</strong>
          <p>Locks when you make a closed fist with your RIGHT hand.</p>
        </div>
        <span className="toggle-label">{fistLock ? 'On' : 'Off'}</span>
        <Toggle checked={fistLock} onChange={setFistLock} />
      </div>
    </section>
  )

  // Camera and sensitivity
  const CameraCard = () => (
    <section className="panel glass">
      <div className="panel-heading heading-between">
        <div className="heading-left">
          <span className="panel-icon"><Camera size={19} /></span>
          <h3>Camera & sensitivity</h3>
        </div>
        <span className="ready-pill">
          <span className="status-dot green" /> Camera ready
        </span>
      </div>

      <label className="field-label" htmlFor="camera">
        Camera source
      </label>

      <select
        id="camera"
        className="select-field"
        value={camera}
        onChange={e => setCamera(e.target.value)}
      >
        <option>Built-in Camera</option>
        <option>External USB Camera</option>
        <option>Virtual Camera</option>
      </select>

      <div className="slider-heading">
        <label className="field-label" htmlFor="sensitivity">
          Detection sensitivity
        </label>
        <strong>{sensitivity}%</strong>
      </div>

      <input
        id="sensitivity"
        className="sensitivity-slider"
        type="range"
        min="0"
        max="100"
        value={sensitivity}
        onChange={e => setSensitivity(Number(e.target.value))}
      />

      <div className="slider-labels">
        <span>Low</span>
        <span>High</span>
      </div>
    </section>
  )

  // General settings
  const GeneralCard = () => (
    <section className="panel glass">
      <div className="panel-heading">
        <span className="panel-icon">
          <SlidersHorizontal size={19} />
        </span>
        <h3>General settings</h3>
      </div>

      <div className="setting-row compact">
        <div className="row-copy">
          <strong>Launch at startup</strong>
        </div>
        <span className="toggle-label">{startup ? 'On' : 'Off'}</span>
        <Toggle checked={startup} onChange={setStartup} />
      </div>

      <div className="setting-row compact">
        <div className="row-copy">
          <strong>Show lock notifications</strong>
        </div>
        <span className="toggle-label">
          {notifications ? 'On' : 'Off'}
        </span>
        <Toggle checked={notifications} onChange={setNotifications} />
      </div>
    </section>
  )

  const DownloadsCard = () => (
    <section className="panel glass">
      <div className="panel-heading">
        <span className="panel-icon"><Download size={19} /></span>
        <h3>Downloads</h3>
      </div>
      <p className="muted">Install VanishLock on another computer.</p>
      <div className="download-buttons">
        <button className="download-button" onClick={() => setModal('Mac')}>
          <Apple size={20} fill="currentColor" />
          <span><strong>Download for Mac</strong><small>macOS</small></span>
          <Download size={16} />
        </button>
        <button className="download-button" onClick={() => setModal('Windows')}>
          <Monitor size={20} />
          <span><strong>Download for Windows</strong><small>Windows 10 / 11</small></span>
          <Download size={16} />
        </button>
      </div>
    </section>
  )

  // Dashboard
  const Dashboard = () => (
    <>
      <Header
        title="Dashboard"
        subtitle="Get to know VanishLock and how it protects your computer."
      />

      <section className="status-card glass">
        <div className="status-content">
          <span className="eyebrow">INTRODUCING VANISHLOCK</span>

          <h2>Your privacy. Your control.</h2>

          <p>
            VanishLock is a smart desktop security application designed
            to protect your computer when you step away or make a
            right-hand fist.
          </p>
        </div>

        <div className="status-visual dashboard-hero-visual">
          <div className="orbit orbit-one" />
          <div className="orbit orbit-two" />
          <div className="shield-circle">
            <img
              src={vanishLogo}
              alt="VanishLock Logo"
              className="vanish-logo dashboard-hero-logo"
            />
          </div>
        </div>
      </section>

      <div className="dashboard-grid">
        <section className="panel glass">
          <div className="panel-heading">
            <span className="panel-icon">
              <Footprints size={19} />
            </span>
            <h3>Walk-away protection</h3>
          </div>
          <p className="muted">
            Your computer locks immediately when you get up and leave.
            No waiting for an inactivity timer.
          </p>
        </section>

        <section className="panel glass">
          <div className="panel-heading">
            <span className="panel-icon">
              <Hand size={19} />
            </span>
            <h3>Gesture-based security</h3>
          </div>
          <p className="muted">
            Make a fist with your right hand to trigger an instant computer lock.
          </p>
        </section>

        <section className="panel glass">
          <div className="panel-heading">
            <span className="panel-icon">
              <ShieldCheck size={19} />
            </span>
            <h3>Privacy first</h3>
          </div>
          <p className="muted">
            Camera processing happens on your device. Your video frames
            are never uploaded or stored.
          </p>
        </section>
      </div>
    </>
  )

  // Protection page: status only
  const Protection = () => (
    <>
      <Header
        title="Protection"
        subtitle="Monitor and control your current protection status."
      />
      <StatusCard />
    </>
  )

  // Settings page
  const SettingsPage = () => (
    <>
      <Header
        title="Settings"
        subtitle="Configure your security and detection preferences."
      />

      <div className="settings-layout">
        <TriggerCard />
        <CameraCard />
        <GeneralCard />

        <section className="panel glass">
          <div className="panel-heading">
            <span className="panel-icon">
              <ShieldCheck size={19} />
            </span>
            <h3>On-device processing</h3>
          </div>

          <p className="muted">
            Camera processing happens locally on your computer.
            Video frames are never uploaded or stored.
          </p>

          <span className="ready-pill">
            <Lock size={13} /> Private by design
          </span>
        </section>
      </div>
    </>
  )

  // Downloads page
  const DownloadsPage = () => (
    <>
      <Header
        title="Downloads"
        subtitle="Choose the version compatible with your computer."
      />

      <section className="panel glass user-manual-card">
        <div className="panel-heading">
          <span className="panel-icon"><BookOpen size={19} /></span>
          <h3>How to Use VanishLock</h3>
        </div>
        <a
          className="small-button manual-download-button"
          href="/VanishLock-User-Manual.pdf"
          download
        >
          <Download size={15} /> Download User Manual
        </a>
      </section>

      <div className="download-platforms">
        <section className="panel glass platform-card">
          <svg width="28" height="28" viewBox="0 0 24 24" fill="currentColor" aria-label="Apple logo" role="img"><path d={siApple.path} /></svg>
          <h3>Install on a Mac</h3>
          <p className="muted">
            Exclusively for Apple Silicon Macs (M1, M2, M3, M4 and newer).
          </p>
          <a
            className="small-button"
            href="https://github.com/tawsiftalha2005/VanishLock/releases/download/v1.0.1/VanishLock-macOS-arm64-v1.0.1.dmg"
          >
            Download for Mac <Download size={14} />
          </a>
        </section>

        <section className="panel glass platform-card">
          <svg width="28" height="28" viewBox="0 0 24 24" fill="currentColor" aria-label="Microsoft Windows logo" role="img"><path d="M0 3.4 9.7 2v8.8H0V3.4Zm10.9-1.6L24 0v10.8H10.9V1.8ZM0 12h9.7v8.8L0 19.4V12Zm10.9 0H24V24l-13.1-1.8V12Z" /></svg>
          <h3>Install on Windows</h3>
          <p className="muted">
            For Windows 10 and Windows 11 computers.
          </p>
          <a
            className="small-button"
            href="https://github.com/tawsiftalha2005/VanishLock/releases/download/v1.0.0/VanishLock-Windows-x64.zip"
          >
            Download for Windows <Download size={14} />
          </a>
        </section>
      </div>
    </>
  )

  return (
    <div className="app-shell">
      <div className="window-bar">
        <div className="window-brand">
          <Lock size={14} />
          <strong>VanishLock</strong>
          <span>/</span>
          <span>{page}</span>
        </div>

        <div className="window-controls">
          <span>−</span>
          <span>□</span>
          <span>×</span>
        </div>
      </div>

      <div className="app-body">
        <aside className="sidebar">
          <div className="brand">
            <div className="brand-mark">
              <img
                src={vanishLogo}
                alt="VanishLock Logo"
                className="vanish-logo sidebar-brand-logo"
              />
            </div>

            <div>
              <strong>VanishLock</strong>
              <span>Desktop security</span>
            </div>
          </div>

          <div className="nav-caption">WORKSPACE</div>

          <nav>
            {navItems.map(({ id, icon: Icon }) => (
              <button
                key={id}
                className={`nav-item ${page === id ? 'selected' : ''}`}
                onClick={() => setPage(id)}
              >
                <Icon size={18} />
                <span>{id}</span>
              </button>
            ))}
          </nav>

          <div className="sidebar-device">
            <span className="row-icon">
              <Lock size={17} />
            </span>
            <div>
              <strong>This device</strong>
              <small>On-device protection</small>
            </div>
          </div>
        </aside>

        <main className="main-content">
          {page === 'Dashboard' && <Dashboard />}
          {page === 'Protection' && <Protection />}
          {page === 'Settings' && <SettingsPage />}
          {page === 'Downloads' && <DownloadsPage />}

          <footer className="creator-footer">
            <strong>Made by Tawsif</strong>
            <div className="creator-mark">TAWSIF</div>
            <small>@VanishLook All Rights Reserved.</small>
          </footer>
        </main>
      </div>

      <div className="floating-contact">
        <p>Have any questions, queries, or improvement suggestions?</p>
        <a
          href="mailto:dev.logic.swe@gmail.com?subject=VanishLock%20Feedback"
          aria-label="Email VanishLock developer"
        >
          <Mail size={22} />
        </a>
      </div>

      {modal && (
        <div
          className="modal-backdrop"
          onClick={() => setModal('')}
        >
          <div
            className="modal glass"
            onClick={e => e.stopPropagation()}
          >
            <button
              className="modal-close"
              onClick={() => setModal('')}
              aria-label="Close"
            >
              <X size={18} />
            </button>

            <div className="modal-success">
              <CheckCircle2 size={30} />
            </div>

            <h2>VanishLock for {modal}</h2>

            <p className="muted">
              The {modal} installer will be available here when the release is published.
            </p>

            <button
              className="primary-button"
              onClick={() => setModal('')}
            >
              Done
            </button>
          </div>
        </div>
      )}
    </div>
  )
}

export default App
