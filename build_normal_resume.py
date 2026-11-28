import os
import subprocess
import pymupdf
import shutil

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def build_normal_resume():
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Kazi Shoiab Ahmed Saad - Resume</title>
<style>
  @page {
    size: letter;
    margin: 0.45in 0.55in 0.42in 0.55in;
  }

  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }

  body {
    font-family: 'Times New Roman', Times, Georgia, serif;
    font-size: 9.8pt;
    line-height: 1.32;
    color: #000;
    background: #fff;
    -webkit-print-color-adjust: exact;
  }

  /* Header */
  .header {
    text-align: center;
    margin-bottom: 8px;
  }

  .name {
    font-size: 21pt;
    font-weight: bold;
    letter-spacing: -0.2px;
    margin-bottom: 3px;
    color: #000;
  }

  .contact-line {
    font-size: 9.2pt;
    color: #111;
    margin-bottom: 2px;
  }

  .links-line {
    font-size: 9pt;
    color: #222;
  }

  .links-line a {
    color: #000;
    text-decoration: none;
  }

  .sep {
    margin: 0 4px;
    color: #555;
  }

  /* Section Styles */
  .section {
    margin-bottom: 7px;
  }

  .section-title {
    font-size: 11.2pt;
    font-weight: bold;
    text-transform: uppercase;
    letter-spacing: 0.3px;
    color: #000;
    margin-bottom: 2px;
  }

  .divider {
    border-bottom: 1px solid #000;
    margin-bottom: 5px;
  }

  /* Two-column entries */
  .entry {
    margin-bottom: 4.5px;
  }

  .entry:last-child {
    margin-bottom: 2px;
  }

  .row-main {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
  }

  .row-sub {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    font-size: 9.3pt;
    margin-top: 0.5px;
  }

  .title-bold {
    font-weight: bold;
    font-size: 9.8pt;
    color: #000;
  }

  .italic-text {
    font-style: italic;
    color: #222;
  }

  .meta-right {
    font-style: italic;
    font-size: 9.2pt;
    color: #222;
    white-space: nowrap;
    text-align: right;
  }

  /* Clean Bullet Points */
  ul.bullets {
    list-style: none;
    padding-left: 0;
    margin-top: 1.5px;
    margin-bottom: 1.5px;
  }

  ul.bullets li {
    position: relative;
    padding-left: 14px;
    margin-bottom: 1.5px;
    text-align: justify;
    text-justify: inter-word;
  }

  ul.bullets li::before {
    content: "•";
    position: absolute;
    left: 3px;
    top: -0.5px;
    font-size: 10pt;
    color: #000;
  }

  /* Skills Rows */
  .skill-row {
    margin-bottom: 2.5px;
    text-align: justify;
    font-size: 9.5pt;
  }

  .skill-label {
    font-weight: bold;
    color: #000;
  }

  /* Project Item */
  .project-item {
    margin-bottom: 4px;
  }

  .project-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
  }

  .project-name {
    font-weight: bold;
    font-size: 9.8pt;
    color: #000;
  }

  .project-stack {
    font-style: italic;
    font-size: 9pt;
    color: #333;
  }
</style>
</head>
<body>

  <!-- Header -->
  <div class="header">
    <div class="name">Kazi Shoiab Ahmed Saad</div>
    <div class="contact-line">
      Dhaka, Bangladesh <span class="sep">|</span>
      hunterkasa@gmail.com <span class="sep">|</span>
      +880 1516-566669
    </div>
    <div class="links-line">
      github.com/hunterkasa <span class="sep">|</span>
      linkedin.com/in/hunterkasa <span class="sep">|</span>
      hunterkasa-eportfolio.vercel.app
    </div>
  </div>

  <!-- Education -->
  <div class="section">
    <div class="section-title">Education</div>
    <div class="divider"></div>

    <div class="entry">
      <div class="row-main">
        <span class="title-bold">American International University-Bangladesh (AIUB)</span>
        <span class="meta-right">Jan 2023 – Expected Apr 2027</span>
      </div>
      <div class="row-sub">
        <span class="italic-text">Bachelor of Science in Computer Science and Engineering (Information Systems)</span>
        <span class="meta-right">Dhaka, Bangladesh</span>
      </div>
      <ul class="bullets">
        <li><b>CGPA: 3.60 / 4.00</b> <span class="sep">|</span> Recipient of <b>5x Dean's List Award</b> for consistent academic excellence (Scholarship).</li>
      </ul>
    </div>
  </div>

  <!-- Technical Skills -->
  <div class="section">
    <div class="section-title">Technical Skills</div>
    <div class="divider"></div>

    <div class="skill-row">
      <span class="skill-label">Programming Languages:</span> C++, C#, Java, Python, C, JavaScript, PHP, SQL, x86 Assembly, HTML/CSS.
    </div>
    <div class="skill-row">
      <span class="skill-label">Frameworks &amp; Backend:</span> ASP.NET Core, Entity Framework Core, RESTful APIs, Tailwind CSS, OpenGL (GLUT).
    </div>
    <div class="skill-row">
      <span class="skill-label">Databases &amp; Tools:</span> PostgreSQL, MySQL, Docker, Git, GitHub, Linux (Bash), Unit Testing.
    </div>
  </div>

  <!-- Competitive Programming Achievements -->
  <div class="section">
    <div class="section-title">Competitive Programming Achievements</div>
    <div class="divider"></div>

    <ul class="bullets">
      <li><b>ICPC Asia Dhaka Regional Preliminary 2025:</b> Ranked <b>35th</b> nationally among university teams across Bangladesh.</li>
      <li><b>AIUB Intra-University Programming Contest 2024:</b> <b>Runner-Up (2nd Place)</b> out of 100+ competing teams.</li>
      <li><b>National Programming Contests (IUPC):</b> Ranked <b>15th</b> at CUET, <b>15th</b> at IUT, <b>19th</b> at Metropolitan University, <b>26th</b> at SUST, and <b>29th</b> at NSUCEC Cybernauts.</li>
      <li><b>Online Problem Solving:</b> Codeforces <b>Expert</b> (Max Rating: <b>1618</b>), LightOJ (236 solves), and over <b>4,300 total problems solved</b> across Codeforces, AtCoder, CSES, and LightOJ.</li>
    </ul>
  </div>

  <!-- Work Experience / Teaching -->
  <div class="section">
    <div class="section-title">Experience</div>
    <div class="divider"></div>

    <div class="entry">
      <div class="row-main">
        <span class="title-bold">Competitive Programming Trainer &amp; Student Mentor</span>
        <span class="meta-right">Apr 2024 – Present</span>
      </div>
      <div class="row-sub">
        <span class="italic-text">American International University-Bangladesh (AIUB ACM Coaching)</span>
        <span class="meta-right">Dhaka, Bangladesh</span>
      </div>
      <ul class="bullets">
        <li>Trained junior students in core data structures, algorithms, graph theory, and dynamic programming.</li>
        <li>Created contest problem sets, wrote test cases and solutions, and hosted practice contest reviews.</li>
        <li>Mentored university teams for national collegiate programming contests (IUPC) and ICPC preliminary rounds.</li>
      </ul>
    </div>
  </div>

  <!-- Projects -->
  <div class="section">
    <div class="section-title">Projects</div>
    <div class="divider"></div>

    <div class="project-item">
      <div class="project-header">
        <span class="project-name">CodeCafe: Online Programming Contest Platform</span>
        <span class="project-stack">PHP, MySQL, JavaScript, HTML/CSS</span>
      </div>
      <ul class="bullets">
        <li>Built an online coding platform where students can browse problems, submit code, and view live ranklists.</li>
        <li>Added teacher and admin tools to create timed contests, upload test cases, and manage user roles.</li>
      </ul>
    </div>

    <div class="project-item">
      <div class="project-header">
        <span class="project-name">Online Examination Management System</span>
        <span class="project-stack">ASP.NET Core, C#, PostgreSQL, Entity Framework</span>
      </div>
      <ul class="bullets">
        <li>Developed a web application for teachers to create and schedule timed exams with automated grading.</li>
        <li>Implemented student login authentication, time-limited test sessions, and secure result storage.</li>
      </ul>
    </div>

    <div class="project-item">
      <div class="project-header">
        <span class="project-name">Space Shooter Game Engine in OpenGL</span>
        <span class="project-stack">C++, OpenGL, GLUT</span>
      </div>
      <ul class="bullets">
        <li>Built a 2D arcade combat game from scratch in C++ using raw OpenGL without external game engines.</li>
        <li>Implemented bounding-box collision detection, particle explosions, and smooth 60 FPS game physics.</li>
      </ul>
    </div>

    <div class="project-item">
      <div class="project-header">
        <span class="project-name">Medical Concept Mapping System</span>
        <span class="project-stack">Python, Machine Learning</span>
      </div>
      <ul class="bullets">
        <li>Created a machine learning program in Python to match and link related medical terms across healthcare datasets.</li>
        <li>Used vector similarity search to help quickly look up matching clinical terms and diagnostic records.</li>
      </ul>
    </div>
  </div>

  <!-- References -->
  <div class="section">
    <div class="section-title">Reference</div>
    <div class="divider"></div>

    <div class="row-main">
      <span class="title-bold">Israfil Diganta</span>
      <span class="meta-right">Dhaka, Bangladesh</span>
    </div>
    <div class="row-sub">
      <span class="italic-text">Senior Software Engineer, Enosis Solutions <span class="sep">|</span> israfildiganta123@gmail.com <span class="sep">|</span> +880 1681-590321</span>
    </div>
  </div>

</body>
</html>"""

    html_file = os.path.abspath("resume_hard_copy.html")
    pdf_file = os.path.abspath("resume_hard_copy.pdf")

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    file_url = "file:///" + html_file.replace("\\", "/")
    cmd = [
        CHROME,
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
        
        # Save preview image
        page0 = doc[0]
        pix = page0.get_pixmap(dpi=150)
        pix.save("resume_hard_copy_preview.png")
        print("Saved preview image: resume_hard_copy_preview.png")

        # Copy to public/resume.pdf
        public_pdf = os.path.abspath("public/resume.pdf")
        shutil.copy2(pdf_file, public_pdf)
        print("Updated public/resume.pdf")
    else:
        print("PDF was not created.")

if __name__ == "__main__":
    build_normal_resume()
