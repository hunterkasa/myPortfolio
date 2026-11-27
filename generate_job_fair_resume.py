import os
import subprocess
import pymupdf

def build_resume():
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Kazi Shoiab Ahmed Saad - Resume</title>
<style>
  @import url('https://fonts.cdnfonts.com/css/latin-modern-roman');

  @page {
    size: letter;
    margin: 0.44in 0.52in 0.40in 0.52in;
  }

  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }

  body {
    font-family: 'Latin Modern Roman', 'CMU Serif', 'Times New Roman', Times, serif;
    font-size: 9.6pt;
    line-height: 1.32;
    color: #111;
    background: #fff;
    -webkit-print-color-adjust: exact;
  }

  /* Header */
  .header {
    text-align: center;
    margin-bottom: 9px;
  }

  .name {
    font-size: 22pt;
    font-weight: bold;
    letter-spacing: -0.2px;
    margin-bottom: 4px;
    color: #000;
  }

  .contact-bar {
    display: flex;
    justify-content: center;
    align-items: center;
    flex-wrap: wrap;
    gap: 13px;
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

  .contact-item:hover {
    text-decoration: underline;
  }

  .icon {
    width: 11px;
    height: 11px;
    vertical-align: middle;
    display: inline-block;
  }

  /* Section Title & Horizontal Rule */
  .section {
    margin-bottom: 7px;
  }

  .section-title {
    font-size: 11.2pt;
    font-weight: bold;
    color: #000;
    margin-bottom: 2px;
    letter-spacing: 0.1px;
  }

  .divider {
    border-bottom: 0.8px solid #000;
    margin-bottom: 5px;
  }

  /* Rows */
  .entry {
    margin-bottom: 5px;
  }

  .entry:last-child {
    margin-bottom: 2px;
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
    font-size: 9.3pt;
    margin-top: 0.5px;
  }

  .role-title {
    font-weight: bold;
    font-size: 9.8pt;
    color: #000;
  }

  .location, .date {
    font-style: italic;
    font-size: 9.1pt;
    color: #333;
    white-space: nowrap;
  }

  .org-name {
    color: #222;
  }

  /* Bullet points matching Israfil's open-circle style */
  ul.bullets {
    list-style: none;
    padding-left: 0;
    margin-top: 2px;
    margin-bottom: 2px;
  }

  ul.bullets li {
    position: relative;
    padding-left: 14px;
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

  /* External link icon */
  .ext-icon {
    width: 8.5px;
    height: 8.5px;
    margin-left: 1.5px;
    margin-right: 2px;
    vertical-align: middle;
    opacity: 0.85;
  }

  /* Projects */
  .project-item {
    margin-bottom: 4px;
  }

  .project-title {
    font-weight: bold;
    font-size: 9.8pt;
    color: #000;
  }

  /* Technologies */
  .tech-row {
    margin-bottom: 2.5px;
    text-align: justify;
    font-size: 9.4pt;
  }

  .tech-label {
    font-weight: bold;
    color: #000;
  }

  /* Footer */
  .footer {
    text-align: center;
    font-size: 8pt;
    font-style: italic;
    color: #666;
    margin-top: 7px;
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
        <li>Mentored ACM ICPC teams and collegiate peers in Data Structures, Advanced Algorithms, Graph Theory, and Dynamic Programming.</li>
        <li>Curated competitive programming problem sets, authored comprehensive editorials, and conducted post-contest review sessions for collegiate bootcamps.</li>
        <li>Coached aspiring competitors on asymptotic optimization, debug strategies, and problem-solving intuition across national arenas.</li>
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
    </div>
  </div>

  <!-- Competitive Programming Achievement -->
  <div class="section">
    <div class="section-title">Competitive Programming Achievement</div>
    <div class="divider"></div>

    <ul class="bullets">
      <li>
        ICPC Asia Dhaka Regional Preliminary Contest 2025: Rank <b>35th</b> 
        <svg class="ext-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
        nationally among elite university teams across Bangladesh.
      </li>
      <li>
        AIUB Intra University Programming Contest 2024: <b>Runner-Up (2nd Place)</b>
        <svg class="ext-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
        out of 100+ competing engineering teams.
      </li>
      <li>
        National Collegiate IUPC Standings: Rank <b>15th</b> at CUET IUPC 2025, <b>15th</b> at IUT IUPC, <b>19th</b> at Metropolitan University IUPC 2025, <b>26th</b> at SUST IUPC 2025, and <b>29th</b> at NSUCEC Cybernauts IUPC
        <svg class="ext-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>.
      </li>
      <li>
        Codeforces max rating <b>Expert- 1618</b> 
        <svg class="ext-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>, 
        LightOJ <b>236 solves</b> 
        <svg class="ext-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>, 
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
        <li>Engineered a high-performance contest platform supporting full problem lifecycle management (solving, authoring, curation, and test-case verification) using PHP, MySQL, JavaScript, and HTML/CSS.</li>
        <li>Architected role-based access control, timed contest creation modules, live dynamic scoreboards, and secured sandbox evaluation for competitive programming workflows.</li>
      </ul>
    </div>

    <div class="project-item">
      <div class="row-top">
        <span class="project-title">Online Examination Management System</span>
        <span class="location">github.com/hunterkasa/Online-Exam-System</span>
      </div>
      <ul class="bullets">
        <li>Designed an enterprise assessment platform enabling instructors to schedule time-delimited exams with automated grading, multi-tier security, and real-time submission tracking.</li>
        <li>Implemented normalized relational persistence with Entity Framework Core, role-based authorization, and RESTful service contracts using ASP.NET Core, C#, and PostgreSQL.</li>
      </ul>
    </div>

    <div class="project-item">
      <div class="row-top">
        <span class="project-title">Cross-Domain Knowledge Mapping for Medical AI</span>
        <span class="location">github.com/hunterkasa/med-ai-mapping</span>
      </div>
      <ul class="bullets">
        <li>Developed graph and vector embedding pipelines linking heterogeneous biomedical concepts across disjoint clinical datasets using Python and machine learning algorithms.</li>
        <li>Analyzed multi-dimensional semantic similarity to enhance domain-specific diagnostic retrieval and knowledge synthesis for clinical decision support.</li>
      </ul>
    </div>
  </div>

  <!-- Technologies -->
  <div class="section">
    <div class="section-title">Technologies</div>
    <div class="divider"></div>

    <div class="tech-row">
      <span class="tech-label">Languages:</span> C++, C#, Java, Python, C, JavaScript, PHP, SQL, x86 Assembly, HTML5, CSS3.
    </div>
    <div class="tech-row">
      <span class="tech-label">Technologies:</span> ASP.NET Core, Entity Framework Core, PostgreSQL, MySQL, Docker, Git, Linux, Tailwind CSS, OpenGL (GLUT), RESTful APIs.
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

    html_file = os.path.abspath("resume_job_fair.html")
    pdf_file = os.path.abspath("resume_job_fair.pdf")
    public_pdf = os.path.abspath("public/resume.pdf")

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    file_url = "file:///" + html_file.replace("\\", "/")
    cmd = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        file_url
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("Chrome exit code:", res.returncode)

    if os.path.exists(pdf_file):
        doc = pymupdf.open(pdf_file)
        print(f"Generated PDF total pages: {len(doc)}")
        for idx, page in enumerate(doc):
            print(f"Page {idx+1} rect: {page.rect}")
        
        # Save preview image for user inspection
        page0 = doc[0]
        pix = page0.get_pixmap(dpi=150)
        pix.save("resume_job_fair_preview.png")
        print("Updated resume_job_fair_preview.png")

        # Copy to public/resume.pdf
        import shutil
        shutil.copy2(pdf_file, public_pdf)
        print("Copied to public/resume.pdf successfully")
    else:
        print("PDF was not created.")

    # Also build the matching LaTeX .tex file
    tex_content = r"""%-------------------------
% Resume in LaTeX
% Author: Kazi Shoiab Ahmed Saad
% Modeled after Israfil Diganta's template
%------------------------

\documentclass[letterpaper,10pt]{article}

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

% Adjust margins
\addtolength{\oddsidemargin}{-0.5in}
\addtolength{\evensidemargin}{-0.5in}
\addtolength{\textwidth}{1in}
\addtolength{\topmargin}{-.5in}
\addtolength{\textheight}{1.0in}

\urlstyle{same}

\raggedbottom
\raggedright
\setlength{\tabcolsep}{0in}

% Sections formatting
\titleformat{\section}{
  \vspace{-5pt}\scshape\raggedright\large\bfseries
}{}{0em}{}[\color{black}\titlerule \vspace{-4pt}]

\begin{document}

%----------HEADING----------
\begin{center}
    {\Huge \scshape Kazi Shoiab Ahmed Saad} \\ \vspace{4pt}
    \small 
    \faEnvelope\ \href{mailto:hunterkasa@gmail.com}{hunterkasa@gmail.com} $|$ 
    \faPhone\ +8801516566669 $|$ 
    \faLinkedin\ \href{https://linkedin.com/in/hunterkasa}{Kazi Shoiab Ahmed Saad} $|$ 
    \faGithub\ \href{https://github.com/hunterkasa}{hunterkasa} $|$ 
    \faGlobe\ \href{https://hunterkasa-eportfolio.vercel.app}{Portfolio}
\end{center}

%-----------EXPERIENCE-----------
\section{Experience}
  \vspace{1pt}
  \textbf{Instructor (ACM ICPC Trainer) / Student Mentor} \hfill \textit{Dhaka, Bangladesh} \\
  \textit{American International University-Bangladesh} \hfill \textit{Apr 2024 -- Present}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=1pt, parsep=0pt, topsep=2pt]
    \item Mentored ACM ICPC teams and collegiate peers in Data Structures, Advanced Algorithms, Graph Theory, and Dynamic Programming.
    \item Curated competitive programming problem sets, authored comprehensive editorials, and conducted post-contest review sessions for collegiate bootcamps.
    \item Coached aspiring competitors on asymptotic optimization, debug strategies, and problem-solving intuition across national arenas.
  \end{itemize}

%-----------EDUCATION-----------
\section{Education}
  \vspace{1pt}
  \textbf{American International University-Bangladesh} \hfill \textit{Jan 2023 -- Expected Apr 2027} \\
  \textit{Bachelor of Science in Computer Science \& Engineering (Information Systems) $\cdot$ CGPA: 3.60 / 4.00} \hfill \textit{Dhaka, Bangladesh}

%-----------COMPETITIVE PROGRAMMING ACHIEVEMENT-----------
\section{Competitive Programming Achievement}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=1.5pt, parsep=0pt, topsep=2pt]
    \item ICPC Asia Dhaka Regional Preliminary Contest 2025: Rank \textbf{35th} \faExternalLink* nationally among elite university teams across Bangladesh.
    \item AIUB Intra University Programming Contest 2024: \textbf{Runner-Up (2nd Place)} \faExternalLink* out of 100+ competing engineering teams.
    \item National Collegiate IUPC Standings: Rank \textbf{15th} at CUET IUPC 2025, \textbf{15th} at IUT IUPC, \textbf{19th} at Metropolitan University IUPC 2025, \textbf{26th} at SUST IUPC 2025, and \textbf{29th} at NSUCEC Cybernauts IUPC \faExternalLink*.
    \item Codeforces max rating \textbf{Expert- 1618} \faExternalLink*, LightOJ \textbf{236 solves} \faExternalLink*, and solved \textbf{4,300+ problems} across multiple online judges (Codeforces, AtCoder, CSES, LightOJ, Toph).
  \end{itemize}

%-----------PROJECTS-----------
\section{Projects}
  \vspace{1pt}
  \textbf{CodeCafe: Online \& Offline Competitive Programming Platform} \hfill \textit{github.com/hunterkasa/CodeCafe}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=1pt, parsep=0pt, topsep=1pt]
    \item Engineered a high-performance contest platform supporting full problem lifecycle management (solving, authoring, curation, and test-case verification) using PHP, MySQL, JavaScript, and HTML/CSS.
    \item Architected role-based access control, timed contest creation modules, live dynamic scoreboards, and secured sandbox evaluation for competitive programming workflows.
  \end{itemize}
  \vspace{2pt}

  \textbf{Online Examination Management System} \hfill \textit{github.com/hunterkasa/Online-Exam-System}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=1pt, parsep=0pt, topsep=1pt]
    \item Designed an enterprise assessment platform enabling instructors to schedule time-delimited exams with automated grading, multi-tier security, and real-time submission tracking.
    \item Implemented normalized relational persistence with Entity Framework Core, role-based authorization, and RESTful service contracts using ASP.NET Core, C\#, and PostgreSQL.
  \end{itemize}
  \vspace{2pt}

  \textbf{Cross-Domain Knowledge Mapping for Medical AI} \hfill \textit{github.com/hunterkasa/med-ai-mapping}
  \begin{itemize}[leftmargin=12pt, label=$\circ$, itemsep=1pt, parsep=0pt, topsep=1pt]
    \item Developed graph and vector embedding pipelines linking heterogeneous biomedical concepts across disjoint clinical datasets using Python and machine learning algorithms.
    \item Analyzed multi-dimensional semantic similarity to enhance domain-specific diagnostic retrieval and knowledge synthesis for clinical decision support.
  \end{itemize}

%-----------TECHNOLOGIES-----------
\section{Technologies}
  \vspace{1pt}
  \textbf{Languages:} C++, C\#, Java, Python, C, JavaScript, PHP, SQL, x86 Assembly, HTML5, CSS3. \\ \vspace{2pt}
  \textbf{Technologies:} ASP.NET Core, Entity Framework Core, PostgreSQL, MySQL, Docker, Git, Linux, Tailwind CSS, OpenGL (GLUT), RESTful APIs.

%-----------REFERENCES-----------
\section{References}
  \vspace{1pt}
  \textbf{Israfil Diganta} \hfill \textit{Dhaka, Bangladesh} \\
  \textit{Senior Software Engineer, Enosis Solutions $\cdot$ israfildiganta123@gmail.com $\cdot$ +880 1681-590321}

\vspace{6pt}
\begin{center}
  \footnotesize \textit{Kazi Shoiab Ahmed Saad -- Page 1 of 1}
\end{center}

\end{document}
"""
    with open("resume_job_fair.tex", "w", encoding="utf-8") as f:
        f.write(tex_content)
    print("Generated resume_job_fair.tex")

if __name__ == "__main__":
    build_resume()
