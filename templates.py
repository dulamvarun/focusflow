"""FocusFlow HTML Page Templates generated purely in Python."""

import html

PYSCRIPT_VERSION = "2026.7.3"


def _safe_theme(theme: str) -> str:
    return "light" if theme == "light" else "dark"


def _safe_palette(palette: str) -> str:
    return "rowdy" if palette == "rowdy" else "original"


def _render_head(title: str, theme: str, palette: str) -> str:
    safe_title = html.escape(title, quote=True)
    safe_theme = _safe_theme(theme)
    safe_palette = _safe_palette(palette)
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="{safe_theme}" data-palette="{safe_palette}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{safe_title}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">
  <link rel="stylesheet" href="https://pyscript.net/releases/{PYSCRIPT_VERSION}/core.css">
  <link rel="stylesheet" href="/style.css">
  <script type="module" src="https://pyscript.net/releases/{PYSCRIPT_VERSION}/core.js"></script>
</head>"""


def _render_login_dialog() -> str:
    return """  <dialog id="loginDialog" class="glass-card login-dialog">
    <form id="loginForm">
      <h3 id="authTitle">Login to FocusFlow</h3>
      <label class="settings-label" id="signupNameLabel" hidden>Student name<input class="settings-input" name="name" autocomplete="name" maxlength="80"></label>
      <label class="settings-label">Email<input class="settings-input" name="email" type="email" autocomplete="username" required></label>
      <label class="settings-label">Password<input class="settings-input" name="password" type="password" autocomplete="current-password" required></label>
      <p id="loginError" role="alert"></p>
      <p id="authMessage" role="status"></p>
      <div class="settings-actions">
        <button class="btn btn-primary" id="authSubmit" type="submit">Login</button>
        <button class="btn btn-secondary" type="button" id="closeLogin">Cancel</button>
        <button class="btn btn-secondary" type="button" id="logoutButton" hidden>Log out</button>
      </div>
    </form>
  </dialog>"""


def _render_ai_coach_card() -> str:
    return """          <aside class="ai-card glass-card" id="ai-coach" aria-label="AI Study Coach">
            <div class="ai-coach-header">
              <div class="ai-avatar">
                <i class="fa-solid fa-robot"></i>
              </div>
              <div>
                <h3 class="ai-name">FocusBot Coach</h3>
                <p class="ai-status"><span class="status-dot"></span> Ready to guide your session</p>
              </div>
            </div>

            <div class="ai-bubble" id="aiAdvice">
              <div class="ai-msg ai-msg-bot">
                <div class="ai-msg-bot-label"><i class="fa-solid fa-robot"></i> FocusBot</div>
                <div>Welcome! I'm FocusBot, your AI study partner. You can ask me anything—from writing essays, solving problems, explaining concepts, to focus tips and study plans. What are we working on today?</div>
              </div>
            </div>

            <div class="ai-actions">
              <button id="getTipBtn" class="btn btn-primary btn-sm" type="button">
                <i class="fa-solid fa-lightbulb"></i> Tip
              </button>
              <button id="getPlanBtn" class="btn btn-secondary btn-sm" type="button">
                <i class="fa-solid fa-calendar-check"></i> 2h Plan
              </button>
              <button id="getMotivationBtn" class="btn btn-secondary btn-sm" type="button">
                <i class="fa-solid fa-fire"></i> Motivate
              </button>
              <button id="clearChatBtn" class="btn btn-secondary btn-sm" type="button" title="Reset chat history">
                <i class="fa-solid fa-rotate-right"></i> Reset
              </button>
            </div>

            <form id="aiChatForm" class="ai-chat-form">
              <div class="ai-input-wrapper">
                <input
                  type="text"
                  id="aiUserInput"
                  class="ai-chat-input"
                  placeholder="Ask FocusBot anything..."
                  autocomplete="off"
                  maxlength="300"
                />
                <button type="submit" id="aiSendBtn" class="btn btn-primary ai-send-btn">
                  <i class="fa-solid fa-paper-plane"></i>
                  <span>Ask</span>
                </button>
              </div>
            </form>
          </aside>"""


def _render_nav(brand_href: str, timer_href: str) -> str:
    return f"""  <header class="navbar analytics-navigation">
    <div class="nav-container">
      <a href="{brand_href}" class="brand">
        <span class="brand-icon"><i class="fa-solid fa-bolt-lightning"></i></span>
        <span class="brand-name">Focus<span class="gradient-text">Flow</span></span>
      </a>
      <div class="nav-links">
        <a href="{timer_href}"><i class="fa-solid fa-stopwatch" aria-hidden="true"></i> Timer</a>
        <a href="/analytics.html" target="_blank" rel="noopener"><i class="fa-solid fa-chart-line" aria-hidden="true"></i> My Analytics</a>
        <a href="#create-account" id="createAccountButton"><i class="fa-solid fa-user-plus" aria-hidden="true"></i> Create Account</a>
        <a href="/ai-coach.html" target="_blank" rel="noopener"><i class="fa-solid fa-robot" aria-hidden="true"></i> AI Coach</a>
      </div>
      <div class="nav-actions">
        <button id="themeToggle" class="icon-button" title="Toggle Theme" aria-label="Toggle theme">
          <i class="fa-solid fa-moon" id="themeIcon"></i>
        </button>
        <a href="#login" id="loginButton"><i class="fa-solid fa-user" aria-hidden="true"></i> <span id="loginLabel">Login</span></a>
      </div>
    </div>
  </header>"""


def _render_pyscript_tag() -> str:
    return '  <script type="py" src="/client.py"></script>'


def render_index_page(theme: str = "dark", palette: str = "original") -> str:
    head = _render_head("FocusFlow — Minimal AI Study Partner & ADHD Focus Player", theme, palette)
    navbar = _render_nav("#", "#timer-demo")
    ai_card = _render_ai_coach_card()
    login_dialog = _render_login_dialog()
    py_tag = _render_pyscript_tag()
    return f"""{head}
<body>
  <svg width="0" height="0" style="position:absolute">
    <defs>
      <linearGradient id="focusGradient" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#a855f7"/>
        <stop offset="50%" stop-color="#3b82f6"/>
        <stop offset="100%" stop-color="#06b6d4"/>
      </linearGradient>
    </defs>
  </svg>

  <div class="bg-glow">
    <div class="glow-orb orb-1"></div>
    <div class="glow-orb orb-2"></div>
    <div class="glow-orb orb-3"></div>
  </div>

  <section id="videoBackground" class="study-split hidden" role="dialog" aria-label="Study With Me">
    <div class="study-video-panel glass-card">
      <div class="study-heading"><h2 id="studyVideoTitle">Study With Me</h2><button id="closeVideoBgBtn" class="btn btn-secondary btn-sm" aria-label="Close study video">Close</button></div>
      <div class="study-screen"><iframe referrerpolicy="strict-origin-when-cross-origin" id="bgVideoIframe" title="Study With Me video" allow="autoplay; encrypted-media; fullscreen" allowfullscreen hidden></iframe><video id="studyNativeVideo" controls playsinline hidden></video></div>
      <p id="studyVideoError" role="status"></p>
      <a id="studyVideoFallback" target="_blank" rel="noopener" hidden>Open saved video on YouTube</a>
      <button id="studyVideoPlay" class="btn btn-secondary btn-sm">Play / Pause</button>
    </div>
    <div id="studyTimerSlot" class="study-timer-slot"></div>
  </section>

{navbar}

  <main>
    <section class="hero-section">
      <div class="container hero-container">
        <h1 class="hero-title">
          Master Your Focus.<br>
          <span class="gradient-text">Background ADHD Audio & Video.</span>
        </h1>
        <p class="hero-subtitle">
          Distraction-free study companion with live Pomodoro timer, AI study coach, and background ADHD soundscapes fetched dynamically from Supabase database.
        </p>
        <div class="hero-buttons">
          <a href="#timer-demo" class="btn btn-primary btn-lg">
            <i class="fa-solid fa-stopwatch" aria-hidden="true"></i> Start Timer
          </a>
          <a href="/ai-coach.html" class="btn btn-secondary btn-lg" target="_blank" rel="noopener">
            <i class="fa-solid fa-robot" aria-hidden="true"></i> AI Coach
          </a>
          <a href="/admin" hidden data-admin-link class="btn btn-outline btn-lg">
            <i class="fa-solid fa-gear"></i> Admin Portal
          </a>
        </div>
      </div>
    </section>

    <div class="focus-mode-toggle-wrapper" style="text-align:center;margin:0 0 12px;">
      <button id="focusModeToggle" class="btn btn-primary btn-lg">
        <i class="fa-solid fa-expand"></i> Enter Focus Mode
      </button>
    </div>

    <section id="timer-demo" class="timer-section">
      <div class="container timer-station-container">
        <div class="section-header">
          <h2 class="section-title">Focus <span class="gradient-text">Study Station</span></h2>
          <p class="section-desc">Manage focus tasks, run interval sessions, and consult your instant AI coach in one unified workspace.</p>
        </div>

        <div class="timer-layout-wrapper">
          <aside class="tasks-sidebar glass-card" id="tasksSidebar" aria-label="Focus Tasks Sidebar">
            <div class="tasks-header">
              <div class="tasks-title-wrap">
                <span class="tasks-icon"><i class="fa-solid fa-list-check"></i></span>
                <h3 class="tasks-title">Focus Tasks</h3>
              </div>
              <span class="tasks-counter" id="tasksCounter" title="Completed / Total tasks">0/0</span>
            </div>

            <form id="taskForm" class="task-input-form">
              <input type="text" id="taskInput" class="task-input" placeholder="Add a focus task..." maxlength="90" autocomplete="off" required />
              <button type="submit" id="addTaskBtn" class="btn btn-primary task-add-btn" title="Add task">
                <i class="fa-solid fa-plus"></i>
              </button>
            </form>

            <div class="tasks-filter-bar">
              <button type="button" class="task-filter-btn active" data-filter="all">All</button>
              <button type="button" class="task-filter-btn" data-filter="active">Active</button>
              <button type="button" class="task-filter-btn" data-filter="completed">Done</button>
            </div>

            <ul class="tasks-list" id="tasksList" aria-live="polite">
            </ul>

            <div class="tasks-footer">
              <span class="tasks-hint"><i class="fa-regular fa-compass"></i> One step at a time</span>
              <button type="button" id="clearCompletedBtn" class="btn-clear-done" title="Clear completed tasks">Clear Done</button>
            </div>
          </aside>

          <div class="timer-card glass-card">
            <div class="timer-modes">
              <button class="mode-tab active" data-time="1500" data-label="Focus Session">Focus (25m)</button>
              <button class="mode-tab" data-time="300" data-label="Short Break">Short Break (5m)</button>
              <button class="mode-tab" data-time="900" data-label="Long Break">Long Break (15m)</button>
            </div>
            <div style="display:flex;justify-content:flex-end;margin-top:8px;margin-bottom:-8px;">
              <button id="timerSettingsBtn" class="icon-button timer-settings-btn" title="Timer Settings"><i class="fa-solid fa-gear"></i></button>
            </div>

            <div class="timer-circle-wrap">
              <svg class="progress-ring" width="220" height="220">
                <circle class="progress-ring-bg" stroke="currentColor" stroke-width="8" fill="transparent" r="95" cx="110" cy="110"/>
                <circle class="progress-ring-fg" id="progressRing" stroke="currentColor" stroke-width="8" fill="transparent" r="95" cx="110" cy="110"/>
              </svg>
              <div class="timer-center-info">
                <span id="timeDisplay" class="time-text">25:00</span>
                <span id="sessionStatus" class="session-label">Ready to Focus</span>
              </div>
            </div>

            <div class="timer-controls">
              <button id="startTimerBtn" class="btn btn-primary btn-lg">
                <i class="fa-solid fa-play" id="playIcon"></i> <span id="startBtnText">Start</span>
              </button>
              <button id="resetTimerBtn" class="btn btn-secondary btn-lg" title="Reset Timer">
                <i class="fa-solid fa-rotate-left"></i> Reset
              </button>
            </div>

            <div class="quick-stats">
              <div class="stat-box">
                <span class="stat-num" id="sessionsCompleted">0</span>
                <span class="stat-text">Sessions Completed</span>
              </div>
              <div class="stat-box">
                <span class="stat-num" id="minutesFocused">0m</span>
                <span class="stat-text">Total Focus Time</span>
              </div>
            </div>
          </div>

{ai_card}
        </div>
      </div>
    </section>
  </main>

  <div id="focusOverlay" class="focus-overlay" aria-modal="true" role="dialog">
    <div class="focus-inner">
      <div class="focus-top-bar">
        <div class="focus-panel-toggles">
          <button id="focusTasksToggle" class="btn btn-secondary btn-sm focus-panel-btn"><i class="fa-solid fa-list-check"></i> Task List</button>
          <button id="focusAIToggle" class="btn btn-secondary btn-sm focus-panel-btn"><i class="fa-solid fa-robot"></i> AI Coach</button>
        </div>
        <button id="exitFocusMode" class="btn btn-danger btn-sm"><i class="fa-solid fa-xmark"></i> Exit Focus Mode</button>
      </div>
      <div class="focus-content" id="focusContent">
      </div>
    </div>
  </div>

  <div class="floating-capsule-player" id="miniPlayer">
    <div class="capsule-left">
      <button type="button" id="musicToggle" class="capsule-cd-icon" aria-label="Minimize music player" aria-expanded="true" aria-controls="trackSelect">
        <i class="fa-solid fa-compact-disc" id="cdIcon"></i>
      </button>
      <div class="capsule-track-info" id="capsuleTrackInfo" title="Click to change track">
        <span id="miniTrackTitle" class="capsule-title">Loading track...</span>
        <span id="miniTrackCategory" class="capsule-sub">ADHD Focus</span>
      </div>
    </div>
    <select id="trackSelect" class="capsule-select-overlay" title="Select ADHD Track"></select>
    <div class="capsule-controls">
      <button id="miniPlayBtn" class="capsule-play-btn" title="Play / Pause">
        <i class="fa-solid fa-play" id="miniPlayIcon"></i>
      </button>
    </div>
  </div>

  <footer class="footer">
    <div class="container footer-content">
      <div class="brand">
        <span class="brand-icon"><i class="fa-solid fa-bolt-lightning"></i></span>
        <span class="brand-name">Focus<span class="gradient-text">Flow</span></span>
      </div>
      <p class="footer-text">Minimal, fast, and distraction-free study workspace powered completely by Python &amp; Supabase.</p>
      <p class="copyright">© 2026 FocusFlow • <a href="/admin" hidden data-admin-link class="footer-admin-link">Admin Portal</a></p>
    </div>
  </footer>

  <div id="timerSettingsModal" class="settings-modal-backdrop" aria-hidden="true">
    <div class="settings-modal glass-card" role="dialog" aria-label="Timer Settings">
      <h3 class="settings-title"><i class="fa-solid fa-gear"></i> Timer Settings</h3>
      <div class="settings-fields">
        <label class="settings-label">Focus Duration (min)
          <input type="number" id="settingFocus" class="settings-input" min="1" max="120" value="25">
        </label>
        <label class="settings-label">Short Break (min)
          <input type="number" id="settingShort" class="settings-input" min="1" max="60" value="5">
        </label>
        <label class="settings-label">Long Break (min)
          <input type="number" id="settingLong" class="settings-input" min="1" max="120" value="15">
        </label>
      </div>
      <p id="settingsError" class="settings-error" style="display:none"></p>
      <div class="settings-actions">
        <button id="settingsSaveBtn" class="btn btn-primary btn-sm">Save</button>
        <button id="settingsCancelBtn" class="btn btn-secondary btn-sm">Cancel</button>
      </div>
    </div>
  </div>
{login_dialog}
{py_tag}
</body>
</html>
"""


def render_admin_page(theme: str = "dark", palette: str = "original") -> str:
    head = _render_head("FocusFlow — Admin Portal (Supabase ADHD Media Management)", theme, palette)
    py_tag = _render_pyscript_tag()
    return f"""{head}
<body class="admin-body">
  <div class="bg-glow">
    <div class="glow-orb orb-1"></div>
    <div class="glow-orb orb-2"></div>
  </div>

  <header class="navbar">
    <div class="nav-container">
      <a href="/index.html" class="brand">
        <span class="brand-icon"><i class="fa-solid fa-bolt-lightning"></i></span>
        <span class="brand-name">Focus<span class="gradient-text">Flow</span> <span class="badge-admin">Admin</span></span>
      </a>
      <div class="nav-links">
        <a href="/index.html"><i class="fa-solid fa-house"></i> Main Site</a>
        <a href="#add-section"><i class="fa-solid fa-plus"></i> Add Media</a>
        <a href="#manage-section"><i class="fa-solid fa-database"></i> Supabase Library</a>
      </div>
      <div class="nav-actions">
        <a href="/index.html" class="btn btn-secondary btn-sm"><i class="fa-solid fa-arrow-left"></i> Back to App</a>
      </div>
    </div>
  </header>

  <main class="container admin-container">
    <div class="supabase-banner glass-card">
      <div class="banner-left">
        <div class="supabase-logo"><i class="fa-solid fa-database"></i></div>
        <div>
          <h3>Supabase Database Integration</h3>
          <p>Project: <code>btxturluhszfkredivbs</code> • Key: <code>sb_publishable_...</code></p>
        </div>
      </div>
      <div class="banner-right">
        <span class="status-badge" id="dbStatusBadge"><i class="fa-solid fa-circle-check"></i> Supabase Connected</span>
      </div>
    </div>

    <div class="admin-stats-grid">
      <div class="stat-card glass-card">
        <span class="stat-icon icon-purple"><i class="fa-solid fa-music"></i></span>
        <div>
          <h4 id="statAudioCount">0</h4>
          <p>ADHD Songs</p>
        </div>
      </div>
      <div class="stat-card glass-card">
        <span class="stat-icon icon-blue"><i class="fa-solid fa-video"></i></span>
        <div>
          <h4 id="statVideoCount">0</h4>
          <p>ADHD Videos</p>
        </div>
      </div>
      <div class="stat-card glass-card">
        <span class="stat-icon icon-green"><i class="fa-solid fa-layer-group"></i></span>
        <div>
          <h4 id="statTotalCount">0</h4>
          <p>Total Items</p>
        </div>
      </div>
    </div>

    <div class="admin-content-grid">
      <section id="add-section" class="glass-card form-card">
        <div class="card-header">
          <h3><i class="fa-solid fa-circle-plus gradient-text"></i> Add New ADHD Song / Video</h3>
          <p>Add background audio or Study With Me videos to your media library.</p>
        </div>

        <form id="addMediaForm">
          <div class="form-group">
            <label for="mediaTitle">Title / Track Name</label>
            <input type="text" id="mediaTitle" placeholder="e.g. 40Hz Gamma Focus Beats" required>
          </div>

          <div class="form-row">
            <div class="form-group">
              <label for="mediaType">Type</label>
              <select id="mediaType" required>
                <option value="audio">🎵 Song (Audio MP3/Stream)</option>
                <option value="video">🎬 Study With Me (YouTube / Direct Video)</option>
              </select>
            </div>

            <div class="form-group">
              <label for="mediaCategory">Category</label>
              <select id="mediaCategory" required>
                <option value="ADHD Focus">ADHD Focus</option>
                <option value="Binaural Beats">Binaural Beats</option>
                <option value="Lo-Fi Beats">Lo-Fi Beats</option>
                <option value="Ambient Sound">Ambient Sound</option>
                <option value="Lofi Video">Lofi Video</option>
                <option value="Study Video">Study Video</option>
              </select>
            </div>
          </div>

          <div class="form-group">
            <label for="mediaUrl">Media URL (Direct MP3/MP4 link or YouTube Embed)</label>
            <input type="url" id="mediaUrl" placeholder="https://cdn.pixabay.com/.../audio.mp3 or https://www.youtube.com/embed/..." required>
          </div>

          <button type="submit" class="btn btn-primary btn-block" id="saveMediaBtn">
            <i class="fa-solid fa-cloud-arrow-up"></i> Add to Media Library
          </button>
          <p id="formFeedback" class="form-feedback"></p>
        </form>
      </section>

      <section id="manage-section" class="glass-card table-card">
        <div class="card-header flex-between">
          <div>
            <h3><i class="fa-solid fa-list-check gradient-text"></i> Current Supabase ADHD Library</h3>
            <p>Manage existing songs and videos. Click Delete to remove from database.</p>
          </div>
          <button id="refreshLibraryBtn" class="btn btn-secondary btn-sm"><i class="fa-solid fa-rotate"></i> Refresh</button>
        </div>

        <div class="table-responsive">
          <table class="admin-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Type</th>
                <th>Title</th>
                <th>Category</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody id="mediaTableBody">
              <tr>
                <td colspan="5" class="text-center py-4">Loading Supabase media items...</td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>
    </div>
  </main>

{py_tag}
</body>
</html>
"""


def render_ai_coach_page(theme: str = "dark", palette: str = "original") -> str:
    head = _render_head("AI Coach — FocusFlow", theme, palette)
    ai_card = _render_ai_coach_card()
    py_tag = _render_pyscript_tag()
    return f"""{head}
<body class="chat-page">
  <main class="chat-page-main">
    <div class="chat-page-controls">
      <a href="/" class="btn btn-secondary btn-sm">Back to FocusFlow</a>
      <button id="themeToggle" class="icon-button" aria-label="Toggle theme"><i id="themeIcon" class="fa-solid fa-moon"></i></button>
    </div>
{ai_card}
  </main>
{py_tag}
</body>
</html>
"""


def render_analytics_page(theme: str = "dark", palette: str = "original") -> str:
    head = _render_head("My Analytics — FocusFlow", theme, palette)
    navbar = _render_nav("/", "/#timer-demo")
    login_dialog = _render_login_dialog()
    py_tag = _render_pyscript_tag()
    return f"""{head}
<body class="analytics-page">
{navbar}

  <main class="container analytics-main">
    <div class="analytics-heading">
      <div><h1>My <span class="gradient-text">Analytics</span></h1><p class="section-desc">Your focus journey, one session at a time.</p></div>
      <button id="refreshAnalytics" class="btn btn-secondary btn-sm">Refresh</button>
    </div>
    <p id="analyticsStatus" role="status">Loading your analytics…</p>
    <section id="analyticsDashboard" hidden>
      <p class="analytics-caption">Last 30 days · Only activity recorded while signed in is included.</p>
      <div class="analytics-summary">
        <article class="glass-card"><span>Focus Mode time</span><strong id="analyticsFocusMode">0m</strong></article>
        <article class="glass-card"><span>Pomodoro focus</span><strong id="analyticsFocus">0m</strong></article>
        <article class="glass-card"><span>Pomodoros completed</span><strong id="analyticsSessions">0</strong></article>
        <article class="glass-card"><span>Break time</span><strong id="analyticsBreak">0m</strong></article>
      </div>
      <div class="analytics-charts">
        <article class="glass-card analytics-chart"><h2>Daily focus &amp; breaks</h2><p>Minutes per day · Last 7 days</p><div class="analytics-legend"><span><i class="legend-focus"></i> Pomodoro focus</span><span><i class="legend-break"></i> Breaks</span></div><svg id="analyticsTimeChart" viewBox="0 0 700 250" role="img" aria-label="Daily Pomodoro focus and break minutes"></svg></article>
        <article class="glass-card analytics-chart"><h2>Completed Pomodoros</h2><p>Sessions per day · Last 7 days</p><svg id="analyticsSessionsChart" viewBox="0 0 700 250" role="img" aria-label="Completed Pomodoro sessions per day"></svg></article>
        <article class="glass-card analytics-chart"><h2>Focus Mode activity</h2><p>Minutes per day · Last 7 days</p><svg id="analyticsModeChart" viewBox="0 0 700 250" role="img" aria-label="Daily time spent in Focus Mode"></svg></article>
        <article class="glass-card analytics-chart"><h2>Focus &amp; break balance</h2><p>Last 30 days · Pomodoro time</p><div id="analyticsBalance" class="analytics-balance" role="img"></div><p id="analyticsBalanceLabel"></p></article>
      </div>
      <p class="analytics-caption">Focus Mode counts time while its workspace is visible. Pomodoro focus and breaks count only while the timer runs. Focus Mode may overlap timer time; these totals are shown separately.</p>
      <details class="glass-card analytics-details"><summary>View daily totals</summary><div class="analytics-table-wrap"><table><thead><tr><th>Date</th><th>Focus Mode</th><th>Pomodoro focus</th><th>Sessions</th><th>Breaks</th></tr></thead><tbody id="analyticsTable"></tbody></table></div></details>
    </section>
  </main>
{login_dialog}
{py_tag}
</body>
</html>
"""
