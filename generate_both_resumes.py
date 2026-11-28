import os
import subprocess
import pymupdf
import shutil

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def render_html_to_pdf(html_path, pdf_path):
    file_url = "file:///" + os.path.abspath(html_path).replace("\\", "/")
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={os.path.abspath(pdf_path)}",
        file_url
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Error compiling {html_path}: {res.stderr}")
        return False

    doc = pymupdf.open(pdf_path)
    print(f"{pdf_path}: {len(doc)} page(s) -> Rect: {doc[0].rect}")
    return len(doc) == 1

def generate_version_1():
    """Version 1: With Experience + 5x Dean's Award + Simple Language"""
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Kazi Shoiab Ahmed Saad - Resume (With Experience)</title>
<style>
  @import url('https://fonts.cdnfonts.com/css/latin-modern-roman');

  @page {
    size: letter;
    margin: 0.42in 0.52in 0.38in 0.52in;
  }

  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }

  body {
    font-family: 'Latin Modern Roman', 'CMU Serif', 'Times New Roman', Times, serif;
    font-size: 9.5pt;
    line-height: 1.30;
    color: #111;
    background: #fff;
    -webkit-print-color-adjust: exact;
  }

  .header {
    text-align: center;
    margin-bottom: 8px;
  }

  .name {
    font-size: 21pt;
    font-weight: bold;
    letter-spacing: -0.2px;
    margin-bottom: 3.5px;
    color: #000;
  }

  .contact-bar {
    display: flex;
    justify-content: center;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    font-size: 8.8pt;
    color: #1a1a1a;
  }

  .contact-item {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    text-decoration: none;
    color: inherit;
  }

  .icon {
    width: 10.5px;
    height: 10.5px;
    vertical-align: middle;
    display: inline-block;
  }

  .section {
    margin-bottom: 6px;
  }

  .section-title {
    font-size: 11pt;
    font-weight: bold;
    color: #000;
    margin-bottom: 2px;
    letter-spacing: 0.1px;
  }

  .divider {
    border-bottom: 0.8px solid #000;
    margin-bottom: 4px;
  }

  .entry {
    margin-bottom: 4px;
  }

  .row-top {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
  }

  .row-sub {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    font-style: italic;
    font-size: 9.2pt;
    margin-top: 0.5px;
  }

  .role-title {
    font-weight: bold;
    font-size: 9.7pt;
    color: #000;
  }

  .location, .date {
    font-style: italic;
    font-size: 9pt;
    color: #222;
    white-space: nowrap;
  }

  .org-name {
    color: #222;
  }

  ul.bullets {
    list-style: none;
    padding-left: 0;
    margin-top: 1.5px;
    margin-bottom: 1.5px;
  }

  ul.bullets li {
    position: relative;
    padding-left: 13px;
    margin-bottom: 1.5px;
    text-align: justify;
    text-justify: inter-word;
  }

  ul.bullets li::before {
    content: "◦";
    position: absolute;
    left: 2px;
    top: -0.5px;
    font-size: 9pt;
    font-weight: bold;
  }

  .ext-icon {
    width: 8px;
    height: 8px;
    margin-left: 1.5px;
    margin-right: 1.5px;
    vertical-align: middle;
    opacity: 0.85;
  }

  .project-item {
    margin-bottom: 3.5px;
  }

  .project-title {
    font-weight: bold;
    font-size: 9.6pt;
    color: #000;
  }

  .tech-row {
    margin-bottom: 2px;
    text-align: justify;
    font-size: 9.3pt;
  }

  .tech-label {
    font-weight: bold;
    color: #000;
  }

  .footer {
    text-align: center;
    font-size: 7.8pt;
    font-style: italic;
    color: #555;
    margin-top: 6px;
  }
</style>
</head>
<body>

  <!-- Header -->
  <div class="header">
    <div class="name">Kazi Shoiab Ahmed Saad</div>
    <div class="contact-bar">
      <a class="contact-item" href="mailto:hunterkasa@gmail.com">
        <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/>
          <polyline points="22,6 12,13 2,6"/>
        </svg>
        hunterkasa@gmail.com
      </a>
      <a class="contact-item" href="tel:+8801516566669">
        <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>
        </svg>
        +8801516566669
      </a>
      <a class="contact-item" href="https://linkedin.com/in/hunterkasa" target="_blank">
        <svg class="icon" viewBox="0 0 24 24" fill="currentColor">
          <path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.46 10.9h2.8v8.37h-2.8v-8.37M7.86 6.72a1.63 1.63 0 1 0 0 3.26 1.63 1.63 0 0 0 0-3.26Z"/>
        </svg>
        Kazi Shoiab Ahmed Saad
      </a>
      <a class="contact-item" href="https://github.com/hunterkasa" target="_blank">
        <svg class="icon" viewBox="0 0 24 24" fill="currentColor">
          <path d="M12 2A10 10 0 0 0 2 12c0 4.42 2.87 8.17 6.84 9.5.5.08.66-.23.66-.5v-1.69c-2.77.6-3.36-1.34-3.36-1.34-.46-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.87 1.52 2.34 1.07 2.91.83.1-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.92 0-1.11.38-2 1.03-2.71-.1-.25-.45-1.29.1-2.64 0 0 .84-.27 2.75 1.02.79-.22 1.65-.33 2.5-.33.85 0 1.71.11 2.5.33 1.91-1.29 2.75-1.02 2.75-1.02.55 1.35.2 2.39.1 2.64.65.71 1.03 1.6 1.03 2.71 0 3.82-2.34 4.66-4.57 4.91.36.31.69.92.69 1.85V21c0 .27.16.59.67.5C19.14 20.16 22 16.42 22 12A10 10 0 0 0 12 2z"/>
        </svg>
        hunterkasa
      </a>
      <a class="contact-item" href="https://hunterkasa-eportfolio.vercel.app" target="_blank">
        <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <circle cx="12" cy="12" r="10"/>
          <line x1="2" y1="12" x2="22" y2="12"/>
          <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>
        </svg>
        Portfolio
      </a>
    </div>
  </div>

  <!-- Experience -->
  <div class="section">
    <div class="section-title">Experience</div>
    <div class="divider"></div>

    <div class="entry">
      <div class="row-top">
        <span class="role-title">Instructor (ACM ICPC Trainer) / Student Mentor</span>
        <span class="location">Dhaka, Bangladesh</span>
      </div>
      <div class="row-sub">
        <span class="org-name">American International University-Bangladesh</span>
        <span class="date">Apr 2024 – Present</span>
      </div>
      <ul class="bullets">
        <li>Trained junior students in core data structures, algorithms, graph theory, and dynamic programming.</li>
        <li>Prepared contest problem sets, wrote editorial solutions, and held problem review sessions for university programming camps.</li>
        <li>Coached student teams for national programming contests (IUPC) and ICPC regionals.</li>
      </ul>
    </div>
  </div>

  <!-- Education -->
  <div class="section">
    <div class="section-title">Education</div>
    <div class="divider"></div>

    <div class="entry">
      <div class="row-top">
        <span class="role-title">American International University-Bangladesh</span>
        <span class="date">Jan 2023 – Expected Apr 2027</span>
      </div>
      <div class="row-sub">
        <span class="org-name">Bachelor of Science in Computer Science & Engineering (Information Systems) · CGPA: 3.60 / 4.00</span>
        <span class="location">Dhaka, Bangladesh</span>
      </div>
      <ul class="bullets">
        <li>Recipient of <b>5x Dean's List Honor Award</b> (Academic Excellence Merit Scholarship).</li>
      </ul>
    </div>
  </div>

  <!-- Competitive Programming Achievement -->
  <div class="section">
    <div class="section-title">Competitive Programming Achievement</div>
    <div class="divider"></div>

    <ul class="bullets">
      <li>
        ICPC Asia Dhaka Regional Preliminary Contest 2025: Ranked <b>35th</b> 
        <svg class="ext-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
        nationally among top university teams across Bangladesh.
      </li>
      <li>
        AIUB Intra University Programming Contest 2024: <b>Runner-Up (2nd Place)</b>
        <svg class="ext-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
        out of 100+ competitors (Individual Contest).
      </li>
      <li>
        National Collegiate Programming Contests (IUPC): Rank <b>15th</b> at CUET IUPC 2025, <b>15th</b> at IUT IUPC, <b>19th</b> at Metropolitan University IUPC 2025, <b>26th</b> at SUST IUPC 2025, and <b>29th</b> at NSUCEC Cybernauts IUPC
        <svg class="ext-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>.
      </li>
      <li>
        Online Judges: Codeforces max rating <b>Expert- 1618</b> 
        <svg class="ext-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>, 
        LightOJ <b>236 solves</b>, 
        and solved <b>4,300+ problems</b> across multiple online judges (Codeforces, AtCoder, CSES, LightOJ, Toph).
      </li>
    </ul>
  </div>

  <!-- Projects -->
  <div class="section">
    <div class="section-title">Projects</div>
    <div class="divider"></div>

    <div class="project-item">
      <div class="row-top">
        <span class="project-title">CodeCafe: Online &amp; Offline Competitive Programming Platform</span>
        <span class="location">github.com/hunterkasa/CodeCafe</span>
      </div>
      <ul class="bullets">
        <li>Built an online contest platform in PHP, MySQL, and JavaScript where students can solve problems, submit code, and view live ranklists.</li>
        <li>Implemented teacher/admin features to create timed contests, upload test cases, and manage user permissions.</li>
      </ul>
    </div>

    <div class="project-item">
      <div class="row-top">
        <span class="project-title">Online Examination Management System</span>
        <span class="location">github.com/hunterkasa/Online-Exam-System</span>
      </div>
      <ul class="bullets">
        <li>Developed a web application using ASP.NET Core and PostgreSQL for teachers to schedule exams with automated grading.</li>
        <li>Implemented user authentication, time-limited tests, and secure database storage for student submissions.</li>
      </ul>
    </div>

    <div class="project-item">
      <div class="row-top">
        <span class="project-title">Medical AI Concept Mapping</span>
        <span class="location">github.com/hunterkasa/med-ai-mapping</span>
      </div>
      <ul class="bullets">
        <li>Created a Python tool using machine learning to link and match related medical terms across different health datasets.</li>
        <li>Used vector similarity search to help clinicians quickly find related diagnostic information.</li>
      </ul>
    </div>
  </div>

  <!-- Technologies -->
  <div class="section">
    <div class="section-title">Technologies</div>
    <div class="divider"></div>

    <div class="tech-row">
      <span class="tech-label">Languages:</span> C++, C, C#, Java, Python, SQL, JavaScript, PHP, x86 Assembly, HTML5, CSS3.
    </div>
    <div class="tech-row">
      <span class="tech-label">Technologies:</span> ASP.NET Core, Entity Framework Core, PostgreSQL, MySQL, Docker, Git, Linux, Tailwind CSS, OpenGL, RESTful APIs.
    </div>
  </div>

  <!-- References -->
  <div class="section">
    <div class="section-title">References</div>
    <div class="divider"></div>

    <div class="row-top">
      <span class="role-title">Israfil Diganta</span>
      <span class="location">Dhaka, Bangladesh</span>
    </div>
    <div class="row-sub">
      <span class="org-name">Senior Software Engineer, Enosis Solutions · israfildiganta123@gmail.com · +880 1681-590321</span>
    </div>
  </div>

  <!-- Footer -->
  <div class="footer">
    Kazi Shoiab Ahmed Saad - Page 1 of 1
  </div>

</body>
</html>"""
    with open("resume_with_experience.html", "w", encoding="utf-8") as f:
        f.write(html)
    render_html_to_pdf("resume_with_experience.html", "resume_with_experience.pdf")

def generate_version_2():
    """Version 2: Without Experience + 4 Projects (added C++ OpenGL Engine) + 5x Dean's Award + Simple Language"""
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Kazi Shoiab Ahmed Saad - Resume (Projects & Skills Focus)</title>
<style>
  @import url('https://fonts.cdnfonts.com/css/latin-modern-roman');

  @page {
    size: letter;
    margin: 0.42in 0.52in 0.38in 0.52in;
  }

  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }

  body {
    font-family: 'Latin Modern Roman', 'CMU Serif', 'Times New Roman', Times, serif;
    font-size: 9.5pt;
    line-height: 1.30;
    color: #111;
    background: #fff;
    -webkit-print-color-adjust: exact;
  }

  .header {
    text-align: center;
    margin-bottom: 8px;
  }

  .name {
    font-size: 21pt;
    font-weight: bold;
    letter-spacing: -0.2px;
    margin-bottom: 3.5px;
    color: #000;
  }

  .contact-bar {
    display: flex;
    justify-content: center;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    font-size: 8.8pt;
    color: #1a1a1a;
  }

  .contact-item {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    text-decoration: none;
    color: inherit;
  }

  .icon {
    width: 10.5px;
    height: 10.5px;
    vertical-align: middle;
    display: inline-block;
  }

  .section {
    margin-bottom: 6px;
  }

  .section-title {
    font-size: 11pt;
    font-weight: bold;
    color: #000;
    margin-bottom: 2px;
    letter-spacing: 0.1px;
  }

  .divider {
    border-bottom: 0.8px solid #000;
    margin-bottom: 4px;
  }

  .entry {
    margin-bottom: 4px;
  }

  .row-top {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
  }

  .row-sub {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    font-style: italic;
    font-size: 9.2pt;
    margin-top: 0.5px;
  }

  .role-title {
    font-weight: bold;
    font-size: 9.7pt;
    color: #000;
  }

  .location, .date {
    font-style: italic;
    font-size: 9pt;
    color: #222;
    white-space: nowrap;
  }

  .org-name {
    color: #222;
  }

  ul.bullets {
    list-style: none;
    padding-left: 0;
    margin-top: 1.5px;
    margin-bottom: 1.5px;
  }

  ul.bullets li {
    position: relative;
    padding-left: 13px;
    margin-bottom: 1.5px;
    text-align: justify;
    text-justify: inter-word;
  }

  ul.bullets li::before {
    content: "◦";
    position: absolute;
    left: 2px;
    top: -0.5px;
    font-size: 9pt;
    font-weight: bold;
  }

  .ext-icon {
    width: 8px;
    height: 8px;
    margin-left: 1.5px;
    margin-right: 1.5px;
    vertical-align: middle;
    opacity: 0.85;
  }

  .project-item {
    margin-bottom: 4px;
  }

  .project-title {
    font-weight: bold;
    font-size: 9.6pt;
    color: #000;
  }

  .tech-row {
    margin-bottom: 2px;
    text-align: justify;
    font-size: 9.3pt;
  }

  .tech-label {
    font-weight: bold;
    color: #000;
  }

  .footer {
    text-align: center;
    font-size: 7.8pt;
    font-style: italic;
    color: #555;
    margin-top: 6px;
  }
</style>
</head>
<body>

  <!-- Header -->
  <div class="header">
    <div class="name">Kazi Shoiab Ahmed Saad</div>
    <div class="contact-bar">
      <a class="contact-item" href="mailto:hunterkasa@gmail.com">
        <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/>
          <polyline points="22,6 12,13 2,6"/>
        </svg>
        hunterkasa@gmail.com
      </a>
      <a class="contact-item" href="tel:+8801516566669">
        <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>
        </svg>
        +8801516566669
      </a>
      <a class="contact-item" href="https://linkedin.com/in/hunterkasa" target="_blank">
        <svg class="icon" viewBox="0 0 24 24" fill="currentColor">
          <path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.46 10.9h2.8v8.37h-2.8v-8.37M7.86 6.72a1.63 1.63 0 1 0 0 3.26 1.63 1.63 0 0 0 0-3.26Z"/>
        </svg>
        Kazi Shoiab Ahmed Saad
      </a>
      <a class="contact-item" href="https://github.com/hunterkasa" target="_blank">
        <svg class="icon" viewBox="0 0 24 24" fill="currentColor">
          <path d="M12 2A10 10 0 0 0 2 12c0 4.42 2.87 8.17 6.84 9.5.5.08.66-.23.66-.5v-1.69c-2.77.6-3.36-1.34-3.36-1.34-.46-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.87 1.52 2.34 1.07 2.91.83.1-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.92 0-1.11.38-2 1.03-2.71-.1-.25-.45-1.29.1-2.64 0 0 .84-.27 2.75 1.02.79-.22 1.65-.33 2.5-.33.85 0 1.71.11 2.5.33 1.91-1.29 2.75-1.02 2.75-1.02.55 1.35.2 2.39.1 2.64.65.71 1.03 1.6 1.03 2.71 0 3.82-2.34 4.66-4.57 4.91.36.31.69.92.69 1.85V21c0 .27.16.59.67.5C19.14 20.16 22 16.42 22 12A10 10 0 0 0 12 2z"/>
        </svg>
        hunterkasa
      </a>
      <a class="contact-item" href="https://hunterkasa-eportfolio.vercel.app" target="_blank">
        <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <circle cx="12" cy="12" r="10"/>
          <line x1="2" y1="12" x2="22" y2="12"/>
          <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1 4-10z"/>
        </svg>
        Portfolio
      </a>
    </div>
  </div>

  <!-- Education -->
  <div class="section">
    <div class="section-title">Education</div>
    <div class="divider"></div>

    <div class="entry">
      <div class="row-top">
        <span class="role-title">American International University-Bangladesh</span>
        <span class="date">Jan 2023 – Expected Apr 2027</span>
      </div>
      <div class="row-sub">
        <span class="org-name">Bachelor of Science in Computer Science & Engineering (Information Systems) · CGPA: 3.60 / 4.00</span>
        <span class="location">Dhaka, Bangladesh</span>
      </div>
      <ul class="bullets">
        <li>Recipient of <b>5x Dean's List Honor Award</b> (Academic Excellence Merit Scholarship).</li>
      </ul>
    </div>
  </div>

  <!-- Competitive Programming Achievement -->
  <div class="section">
    <div class="section-title">Competitive Programming Achievement</div>
    <div class="divider"></div>

    <ul class="bullets">
      <li>
        ICPC Asia Dhaka Regional Preliminary Contest 2025: Ranked <b>35th</b> 
        <svg class="ext-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
        nationally among top university teams across Bangladesh.
      </li>
      <li>
        AIUB Intra University Programming Contest 2024: <b>Runner-Up (2nd Place)</b>
        <svg class="ext-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
        out of 100+ competitors (Individual Contest).
      </li>
      <li>
        National Collegiate Programming Contests (IUPC): Rank <b>15th</b> at CUET IUPC 2025, <b>15th</b> at IUT IUPC, <b>19th</b> at Metropolitan University IUPC 2025, <b>26th</b> at SUST IUPC 2025, and <b>29th</b> at NSUCEC Cybernauts IUPC
        <svg class="ext-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>.
      </li>
      <li>
        Online Judges: Codeforces max rating <b>Expert- 1618</b> 
        <svg class="ext-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>, 
        LightOJ <b>236 solves</b>, 
        and solved <b>4,300+ problems</b> across multiple online judges (Codeforces, AtCoder, CSES, LightOJ, Toph).
      </li>
    </ul>
  </div>

  <!-- Projects -->
  <div class="section">
    <div class="section-title">Projects</div>
    <div class="divider"></div>

    <div class="project-item">
      <div class="row-top">
        <span class="project-title">CodeCafe: Online &amp; Offline Competitive Programming Platform</span>
        <span class="location">github.com/hunterkasa/CodeCafe</span>
      </div>
      <ul class="bullets">
        <li>Built an online contest platform in PHP, MySQL, and JavaScript where students can solve problems, submit code, and view live ranklists.</li>
        <li>Implemented teacher/admin features to create timed contests, upload test cases, and manage user permissions.</li>
      </ul>
    </div>

    <div class="project-item">
      <div class="row-top">
        <span class="project-title">Online Examination Management System</span>
        <span class="location">github.com/hunterkasa/Online-Exam-System</span>
      </div>
      <ul class="bullets">
        <li>Developed a web application using ASP.NET Core and PostgreSQL for teachers to schedule exams with automated grading.</li>
        <li>Implemented user authentication, time-limited tests, and secure database storage for student submissions.</li>
      </ul>
    </div>

    <div class="project-item">
      <div class="row-top">
        <span class="project-title">Space Shooter Game Engine in OpenGL &amp; C++</span>
        <span class="location">github.com/hunterkasa/space-shooter-opengl</span>
      </div>
      <ul class="bullets">
        <li>Built a 2D arcade combat game from scratch in C++ using OpenGL and GLUT without third-party game engines.</li>
        <li>Implemented custom collision detection (AABB), particle explosion animations, and real-time game physics at 60 FPS.</li>
      </ul>
    </div>

    <div class="project-item">
      <div class="row-top">
        <span class="project-title">Medical AI Concept Mapping</span>
        <span class="location">github.com/hunterkasa/med-ai-mapping</span>
      </div>
      <ul class="bullets">
        <li>Created a Python tool using machine learning to link and match related medical terms across different health datasets.</li>
        <li>Used vector similarity search to help clinicians quickly find related diagnostic information.</li>
      </ul>
    </div>
  </div>

  <!-- Technologies -->
  <div class="section">
    <div class="section-title">Technologies</div>
    <div class="divider"></div>

    <div class="tech-row">
      <span class="tech-label">Languages:</span> C++, C, C#, Java, Python, SQL, JavaScript, PHP, x86 Assembly, HTML5, CSS3.
    </div>
    <div class="tech-row">
      <span class="tech-label">Technologies:</span> ASP.NET Core, Entity Framework Core, PostgreSQL, MySQL, Docker, Git, Linux, Tailwind CSS, OpenGL, RESTful APIs.
    </div>
  </div>

  <!-- References -->
  <div class="section">
    <div class="section-title">References</div>
    <div class="divider"></div>

    <div class="row-top">
      <span class="role-title">Israfil Diganta</span>
      <span class="location">Dhaka, Bangladesh</span>
    </div>
    <div class="row-sub">
      <span class="org-name">Senior Software Engineer, Enosis Solutions · israfildiganta123@gmail.com · +880 1681-590321</span>
    </div>
  </div>

  <!-- Footer -->
  <div class="footer">
    Kazi Shoiab Ahmed Saad - Page 1 of 1
  </div>

</body>
</html>"""
    with open("resume_without_experience.html", "w", encoding="utf-8") as f:
        f.write(html)
    render_html_to_pdf("resume_without_experience.html", "resume_without_experience.pdf")

def generate_tex_files():
    # TeX for Version 1
    tex_v1 = r"""\documentclass[letterpaper,10pt]{article}
\usepackage{latexsym}
\usepackage[empty]{fullpage}
\usepackage{titlesec}
\usepackage{marvosym}
\usepackage[usenames,dvipsnames]{color}
\usepackage{verbatim}
\usepackage{enumitem}
\usepackage[hidelinks]{hyperref}
\usepackage{fancyhdr}
\usepackage[english]{babel}
\usepackage{tabularx}
\usepackage{fontawesome5}

\pagestyle{fancy}
\fancyhf{}
\fancyfoot{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}

\addtolength{\oddsidemargin}{-0.5in}
\addtolength{\evensidemargin}{-0.5in}
\addtolength{\textwidth}{1in}
\addtolength{\topmargin}{-.5in}
\addtolength{\textheight}{1.0in}

\urlstyle{same}
\raggedbottom
\raggedright
\setlength{\tabcolsep}{0in}

\titleformat{\section}{
  \vspace{-5pt}\scshape\raggedright\large\bfseries
}{}{0em}{}[\color{black}\titlerule \vspace{-4pt}]

\begin{document}

\begin{center}
    {\Huge \scshape Kazi Shoiab Ahmed Saad} \\ \vspace{3pt}
    \small 
    \faEnvelope\ \href{mailto:hunterkasa@gmail.com}{hunterkasa@gmail.com} $|$ 
    \faPhone\ +8801516566669 $|$ 
    \faLinkedin\ \href{https://linkedin.com/in/hunterkasa}{Kazi Shoiab Ahmed Saad} $|$ 
    \faGithub\ \href{https://github.com/hunterkasa}{hunterkasa} $|$ 
    \faGlobe\ \href{https://hunterkasa-eportfolio.vercel.app}{Portfolio}
\end{center}

\section{Experience}
  \vspace{1pt}
  \textbf{Instructor (ACM ICPC Trainer) / Student Mentor} \hfill \textit{Dhaka, Bangladesh} \\
  \textit{American International University-Bangladesh} \hfill \textit{Apr 2024 -- Present}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=1pt, parsep=0pt, topsep=1.5pt]
    \item Trained junior students in core data structures, algorithms, graph theory, and dynamic programming.
    \item Prepared contest problem sets, wrote editorial solutions, and held problem review sessions for university programming camps.
    \item Coached student teams for national programming contests (IUPC) and ICPC regionals.
  \end{itemize}

\section{Education}
  \vspace{1pt}
  \textbf{American International University-Bangladesh} \hfill \textit{Jan 2023 -- Expected Apr 2027} \\
  \textit{Bachelor of Science in Computer Science \& Engineering (Information Systems) $\cdot$ CGPA: 3.60 / 4.00} \hfill \textit{Dhaka, Bangladesh}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=0pt, parsep=0pt, topsep=1pt]
    \item Recipient of \textbf{5x Dean's List Honor Award} (Academic Excellence Merit Scholarship).
  \end{itemize}

\section{Competitive Programming Achievement}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=1pt, parsep=0pt, topsep=1.5pt]
    \item ICPC Asia Dhaka Regional Preliminary Contest 2025: Ranked \textbf{35th} \faExternalLink* nationally among top university teams across Bangladesh.
    \item AIUB Intra University Programming Contest 2024: \textbf{Runner-Up (2nd Place)} \faExternalLink* out of 100+ competitors (Individual Contest).
    \item National Collegiate Programming Contests (IUPC): Rank \textbf{15th} at CUET IUPC 2025, \textbf{15th} at IUT IUPC, \textbf{19th} at Metropolitan University IUPC 2025, \textbf{26th} at SUST IUPC 2025, and \textbf{29th} at NSUCEC Cybernauts IUPC \faExternalLink*.
    \item Online Judges: Codeforces max rating \textbf{Expert- 1618} \faExternalLink*, LightOJ \textbf{236 solves}, and solved \textbf{4,300+ problems} across multiple online judges (Codeforces, AtCoder, CSES, LightOJ, Toph).
  \end{itemize}

\section{Projects}
  \vspace{1pt}
  \textbf{CodeCafe: Online \& Offline Competitive Programming Platform} \hfill \textit{github.com/hunterkasa/CodeCafe}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=1pt, parsep=0pt, topsep=1pt]
    \item Built an online contest platform in PHP, MySQL, and JavaScript where students can solve problems, submit code, and view live ranklists.
    \item Implemented teacher/admin features to create timed contests, upload test cases, and manage user permissions.
  \end{itemize}
  \vspace{2pt}

  \textbf{Online Examination Management System} \hfill \textit{github.com/hunterkasa/Online-Exam-System}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=1pt, parsep=0pt, topsep=1pt]
    \item Developed a web application using ASP.NET Core and PostgreSQL for teachers to schedule exams with automated grading.
    \item Implemented user authentication, time-limited tests, and secure database storage for student submissions.
  \end{itemize}
  \vspace{2pt}

  \textbf{Medical AI Concept Mapping} \hfill \textit{github.com/hunterkasa/med-ai-mapping}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=1pt, parsep=0pt, topsep=1pt]
    \item Created a Python tool using machine learning to link and match related medical terms across different health datasets.
    \item Used vector similarity search to help clinicians quickly find related diagnostic information.
  \end{itemize}

\section{Technologies}
  \vspace{1pt}
  \textbf{Languages:} C++, C, C\#, Java, Python, SQL, JavaScript, PHP, x86 Assembly, HTML5, CSS3. \\ \vspace{2pt}
  \textbf{Technologies:} ASP.NET Core, Entity Framework Core, PostgreSQL, MySQL, Docker, Git, Linux, Tailwind CSS, OpenGL, RESTful APIs.

\section{References}
  \vspace{1pt}
  \textbf{Israfil Diganta} \hfill \textit{Dhaka, Bangladesh} \\
  \textit{Senior Software Engineer, Enosis Solutions $\cdot$ israfildiganta123@gmail.com $\cdot$ +880 1681-590321}

\vspace{5pt}
\begin{center}
  \footnotesize \textit{Kazi Shoiab Ahmed Saad -- Page 1 of 1}
\end{center}

\end{document}
"""
    with open("resume_with_experience.tex", "w", encoding="utf-8") as f:
        f.write(tex_v1)

    # TeX for Version 2 (Without Experience)
    tex_v2 = r"""\documentclass[letterpaper,10pt]{article}
\usepackage{latexsym}
\usepackage[empty]{fullpage}
\usepackage{titlesec}
\usepackage{marvosym}
\usepackage[usenames,dvipsnames]{color}
\usepackage{verbatim}
\usepackage{enumitem}
\usepackage[hidelinks]{hyperref}
\usepackage{fancyhdr}
\usepackage[english]{babel}
\usepackage{tabularx}
\usepackage{fontawesome5}

\pagestyle{fancy}
\fancyhf{}
\fancyfoot{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}

\addtolength{\oddsidemargin}{-0.5in}
\addtolength{\evensidemargin}{-0.5in}
\addtolength{\textwidth}{1in}
\addtolength{\topmargin}{-.5in}
\addtolength{\textheight}{1.0in}

\urlstyle{same}
\raggedbottom
\raggedright
\setlength{\tabcolsep}{0in}

\titleformat{\section}{
  \vspace{-5pt}\scshape\raggedright\large\bfseries
}{}{0em}{}[\color{black}\titlerule \vspace{-4pt}]

\begin{document}

\begin{center}
    {\Huge \scshape Kazi Shoiab Ahmed Saad} \\ \vspace{3pt}
    \small 
    \faEnvelope\ \href{mailto:hunterkasa@gmail.com}{hunterkasa@gmail.com} $|$ 
    \faPhone\ +8801516566669 $|$ 
    \faLinkedin\ \href{https://linkedin.com/in/hunterkasa}{Kazi Shoiab Ahmed Saad} $|$ 
    \faGithub\ \href{https://github.com/hunterkasa}{hunterkasa} $|$ 
    \faGlobe\ \href{https://hunterkasa-eportfolio.vercel.app}{Portfolio}
\end{center}

\section{Education}
  \vspace{1pt}
  \textbf{American International University-Bangladesh} \hfill \textit{Jan 2023 -- Expected Apr 2027} \\
  \textit{Bachelor of Science in Computer Science \& Engineering (Information Systems) $\cdot$ CGPA: 3.60 / 4.00} \hfill \textit{Dhaka, Bangladesh}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=0pt, parsep=0pt, topsep=1pt]
    \item Recipient of \textbf{5x Dean's List Honor Award} (Academic Excellence Merit Scholarship).
  \end{itemize}

\section{Competitive Programming Achievement}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=1pt, parsep=0pt, topsep=1.5pt]
    \item ICPC Asia Dhaka Regional Preliminary Contest 2025: Ranked \textbf{35th} \faExternalLink* nationally among top university teams across Bangladesh.
    \item AIUB Intra University Programming Contest 2024: \textbf{Runner-Up (2nd Place)} \faExternalLink* out of 100+ competitors (Individual Contest).
    \item National Collegiate Programming Contests (IUPC): Rank \textbf{15th} at CUET IUPC 2025, \textbf{15th} at IUT IUPC, \textbf{19th} at Metropolitan University IUPC 2025, \textbf{26th} at SUST IUPC 2025, and \textbf{29th} at NSUCEC Cybernauts IUPC \faExternalLink*.
    \item Online Judges: Codeforces max rating \textbf{Expert- 1618} \faExternalLink*, LightOJ \textbf{236 solves}, and solved \textbf{4,300+ problems} across multiple online judges (Codeforces, AtCoder, CSES, LightOJ, Toph).
  \end{itemize}

\section{Projects}
  \vspace{1pt}
  \textbf{CodeCafe: Online \& Offline Competitive Programming Platform} \hfill \textit{github.com/hunterkasa/CodeCafe}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=1pt, parsep=0pt, topsep=1pt]
    \item Built an online contest platform in PHP, MySQL, and JavaScript where students can solve problems, submit code, and view live ranklists.
    \item Implemented teacher/admin features to create timed contests, upload test cases, and manage user permissions.
  \end{itemize}
  \vspace{2pt}

  \textbf{Online Examination Management System} \hfill \textit{github.com/hunterkasa/Online-Exam-System}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=1pt, parsep=0pt, topsep=1pt]
    \item Developed a web application using ASP.NET Core and PostgreSQL for teachers to schedule exams with automated grading.
    \item Implemented user authentication, time-limited tests, and secure database storage for student submissions.
  \end{itemize}
  \vspace{2pt}

  \textbf{Space Shooter Game Engine in OpenGL \& C++} \hfill \textit{github.com/hunterkasa/space-shooter-opengl}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=1pt, parsep=0pt, topsep=1pt]
    \item Built a 2D arcade combat game from scratch in C++ using OpenGL and GLUT without third-party game engines.
    \item Implemented custom collision detection (AABB), particle explosion animations, and real-time game physics at 60 FPS.
  \end{itemize}
  \vspace{2pt}

  \textbf{Medical AI Concept Mapping} \hfill \textit{github.com/hunterkasa/med-ai-mapping}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=1pt, parsep=0pt, topsep=1pt]
    \item Created a Python tool using machine learning to link and match related medical terms across different health datasets.
    \item Used vector similarity search to help clinicians quickly find related diagnostic information.
  \end{itemize}

\section{Technologies}
  \vspace{1pt}
  \textbf{Languages:} C++, C, C\#, Java, Python, SQL, JavaScript, PHP, x86 Assembly, HTML5, CSS3. \\ \vspace{2pt}
  \textbf{Technologies:} ASP.NET Core, Entity Framework Core, PostgreSQL, MySQL, Docker, Git, Linux, Tailwind CSS, OpenGL, RESTful APIs.

\section{References}
  \vspace{1pt}
  \textbf{Israfil Diganta} \hfill \textit{Dhaka, Bangladesh} \\
  \textit{Senior Software Engineer, Enosis Solutions $\cdot$ israfildiganta123@gmail.com $\cdot$ +880 1681-590321}

\vspace{5pt}
\begin{center}
  \footnotesize \textit{Kazi Shoiab Ahmed Saad -- Page 1 of 1}
\end{center}

\end{document}
"""
    with open("resume_without_experience.tex", "w", encoding="utf-8") as f:
        f.write(tex_v2)

if __name__ == "__main__":
    generate_version_1()
    generate_version_2()
    generate_tex_files()
    
    # Also update public/resume.pdf with version 1 by default
    shutil.copy2("resume_with_experience.pdf", "public/resume.pdf")
    print("Updated public/resume.pdf with print-optimized resume_with_experience.pdf")
