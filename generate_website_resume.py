import os
import subprocess
import pymupdf

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def build_website_resume():
    html_file = os.path.abspath("website_resume.html")
    pdf_file = os.path.abspath("public/resume.pdf")

    file_url = "file:///" + html_file.replace("\\", "/")
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--virtual-time-budget=5000",
        f"--print-to-pdf={pdf_file}",
        file_url,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("Chrome exit code:", res.returncode)
    if res.stderr:
        print("Chrome stderr:", res.stderr.strip())

    if not os.path.exists(pdf_file):
        raise RuntimeError("Failed to generate public/resume.pdf")

    doc = pymupdf.open(pdf_file)
    print(f"Page count: {len(doc)}")
    for i, page in enumerate(doc):
        print(f"Page {i + 1} rect: {page.rect}")
        print(f"Page {i + 1} links: {len(page.get_links())}")
        for link in page.get_links():
            print("  LINK:", link.get("uri"))
        text = page.get_text("text")
        print("Has em dash:", "—" in text)
        fonts = [(f[1], f[2], f[3]) for f in page.get_fonts(full=True)]
        print("Embedded fonts:", fonts)
        print("Vector drawings count:", len(page.get_drawings()))
        print("=== ATS EXTRACTED TEXT ORDER ===")
        print(text)
    doc.close()


if __name__ == "__main__":
    build_website_resume()
