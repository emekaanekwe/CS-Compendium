#!/usr/bin/env python3

import argparse
import sys
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (HRFlowable, KeepTogether, Paragraph,
                                SimpleDocTemplate, Spacer)

# ===
# CONTENT
# ===

NAME = "EMEKA ANEKWE"

CONTACT = {
    "location": "Melbourne, VIC",
    "phone": "+61 429 864 790",
    "email": "ea.anekwe@gmail.com",
    "linkedin": "linkedin.com/in/emeka-programmer",
    "github": "github.com/emekaanekwe",
}

# Availability line under the contact details. Check your break dates and any
# visa work conditions before saying "full-time".
AVAILABILITY = ("Available full-time until late February 2027, "
                "then part-time during semester")

SUMMARY = (
    "Master of Artificial Intelligence student at Monash University with a "
    "background in research software development and team leadership. "
    "Fine-tuned BERT to 94.5% test accuracy on question classification, "
    "built neural networks and classical ML models from scratch in NumPy, "
    "and builds multi-agent LLM systems with LangGraph."
)

EDUCATION = [
    {
        "title": "Master of Artificial Intelligence",
        "org": "Monash University, Clayton, VIC",
        "dates": "TODO start month/year – Expected TODO month/year",
        "lines": ["Relevant units: Machine Learning, Deep Learning, "
                  "Natural Language Processing, Industry Experience Studio"],
    },
    {
        "title": "Master of Philosophy",
        "org": "Northern Illinois University, DeKalb, IL, USA",
        "dates": "Aug 2011 – Jul 2013",
        "lines": ["Focus: Philosophy of Biology, Social and Political Philosophy"],
    },
    {
        "title": "Bachelor of Arts in Spanish, Minor in Japanese",
        "org": "University of Illinois at Urbana-Champaign, IL, USA",
        # Check: the Basque study abroad (2006) is earlier than this start date.
        "dates": "Jan 2007 – Jul 2009",
        "lines": ["Study abroad: Kanda University of International Studies, "
                  "Japan (2008); University of the Basque Country, Spain (2006)"],
    },
]

# Coursework projects. Every number below comes from your saved notebook
# outputs; each one is labelled test or validation.
ML_PROJECTS = [
    {
        "title": "NLP Question Classification: From RNNs to Fine-Tuned BERT",
        "org": "FIT5215 Deep Learning",
        "dates": "2026",
        "bullets": [
            "Fine-tuned BERT for 6-class question classification (TREC), reaching "
            "94.5% test accuracy on 200 held-out questions, 31 points above a "
            "TextCNN baseline",
            "Benchmarked 20 model configurations in PyTorch on a fixed "
            "train/validation/test split, from GloVe + logistic regression through "
            "RNN, LSTM, GRU, attention and Transformer encoders to BERT",
            "Implemented prefix tuning on frozen BERT with only 8,454 trainable "
            "parameters, reaching 80.5% validation accuracy, 9 points above a "
            "12-layer Transformer trained from scratch",
        ],
        "tech": "PyTorch, Hugging Face Transformers, gensim (GloVe), scikit-learn",
    },
    {
        "title": "Neural Networks and Optimisers from First Principles",
        "org": "FIT5215 Deep Learning / FIT5201 Machine Learning",
        "dates": "2026",
        "bullets": [
            "Hand-wrote momentum SGD and Adagrad update rules in PyTorch; a "
            "32,940-parameter feed-forward network reached 97.2% test accuracy "
            "on MNIST",
            "Built a backpropagation network in NumPy and tuned 48 settings, "
            "cutting test error from 12.9% to 8.7% (3-seed mean) against a "
            "perceptron baseline",
        ],
        "tech": "PyTorch, NumPy",
    },
    {
        # Confirm Assignment01_solution.ipynb is your own work before keeping
        # the Gaussian Bayes and KNN bullets.
        "title": "Classical Machine Learning from Scratch",
        "org": "FIT5201 Machine Learning",
        "dates": "2026",
        "bullets": [
            "Implemented KNN, ridge regression by SGD, three Gaussian Bayes "
            "classifiers, EM mixture models and an autoencoder in NumPy",
            "Gaussian Bayes classifiers reached up to 96.5% test accuracy on "
            "breast-cancer data, benchmarked against logistic regression across "
            "280 learning-curve fits",
            "Used nested blocked cross-validation for KNN model selection, and "
            "ran soft and hard EM clustering over 2,373 documents x 30,288 terms",
        ],
        "tech": "NumPy, SciPy, scikit-learn, pandas, Matplotlib",
    },
]

PERSONAL_PROJECTS = [
    {
        "title": "Multi-Agent Data Analysis and Evaluation System",
        "org": "Personal project",  # add the GitHub repo URL here
        "dates": "Jan 2025 – Present",
        "bullets": [
            "Built a multi-agent LLM pipeline for data analysis, using LangGraph "
            "to orchestrate the agents",
            "Traced and evaluated agent runs with LangSmith; built a Streamlit "
            "front end to visualise results",
            # Optional, worth adding if you have it: how many agents and what
            # each does, or a measured result (accuracy, cost, latency).
        ],
        # Name the LLM API you used (e.g. OpenAI, Anthropic) in place of "LLM APIs".
        "tech": "Python, LangGraph, LangSmith, Streamlit, LLM APIs",
    },
    {
        "title": "Societal Evolution Simulator",
        "org": "Personal project",
        "dates": "Aug 2025 – Present",
        "bullets": [
            "Designing a grid-based multi-agent reinforcement learning simulation "
            "in which country agents, each running a different RL policy class, "
            "compete and cooperate",
            "Landmasses set the game played when agents meet (conquest or "
            "cooperation), and crossing between landmasses carries a resource "
            "cost; grounded in ecological-evolutionary theories of how "
            "societies form",
        ],
        "tech": "PyTorch, Gymnasium, SciPy, TensorBoard, Plotly",
    },
]

# Listed newest first.
EXPERIENCE = [
    {
        "title": "Pedestrian Operations Specialist (Google Street View)",
        "org": "Tech Mahindra, contracted to Google | Las Vegas, NV, USA",
        "dates": "Mar 2023 – Nov 2023 | Full-time",
        "bullets": [
            "Captured Street View imagery of about 300 km of footpaths across a "
            "10 x 3 km area around the Las Vegas Strip using Google's Trekker "
            "camera system",
            "Logged route plans, coverage data, fuel use and expenses at the "
            "start and end of every shift",
        ],
    },
    {
        "title": "Software Developer Trainee (Full-Stack)",
        "org": "Software Development Mastery, Inc.",
        "dates": "May 2019 – Aug 2019 | Part-time",
        "bullets": [
            "Built JavaScript and React applications from scratch and delivered "
            "them to team deadlines",
        ],
    },
    {
        # These dates overlap Asurion (both listed full-time). If one was
        # part-time, change it here; if both were full-time, that's fine to keep.
        "title": "Security Officer and Dispatch Leader",
        "org": "MGM Resorts International | Las Vegas, NV, USA",
        "dates": "Jul 2016 – Aug 2019 | Full-time",
        "bullets": [
            "Directed security officers from the dispatch room, coordinating "
            "everything from guest assistance to emergencies involving police, "
            "fire and medical response teams",
        ],
    },
    {
        "title": "Tech Coach Manager and Peer Advisor",
        "org": "Asurion LLC",
        "dates": "Dec 2016 – Jun 2019 | Full-time",
        "bullets": [
            "Led a team of 12: reviewed 70 calls per week, ran coaching sessions "
            "and built a macro-driven Outlook tool to analyse call data",
            # Check the wording matches your record ("top 5%-25%" originally).
            "Consistently ranked in the top 25% (peaking at top 5%) of 9,000+ "
            "tech experts company-wide",
            "Resolved technical issues for 100+ customers per shift, from device "
            "resets to ISP network access and IMEI re-registration",
        ],
    },
    {
        "title": "Lead Software Developer",
        "org": "Kirk Lab, Speech and Hearing Sciences, University of Illinois",
        "dates": "Aug 2015 – Aug 2016 | Full-time",
        "bullets": [
            "Built an automated listening-test application in MATLAB and Python, "
            "packaged as a Windows executable, presenting 7,000+ randomised "
            "audio pairs for naturalness judgements",
            "Automated the export of participant responses into colour-coded "
            "Excel reports for analysis",
            "Presented literature reviews on word-recognition research at weekly "
            "lab meetings",
        ],
    },
]

SKILLS = [
    ("Programming", "Python, SQL, JavaScript, Java, R, MATLAB, Kotlin, Bash"),
    ("ML and Deep Learning", "PyTorch, Hugging Face Transformers, scikit-learn, "
                             "NumPy, pandas, SciPy, gensim, Matplotlib, "
                             "Gymnasium, TensorBoard"),
    ("LLMs and Agents", "LangGraph, LangSmith, Streamlit"),
    ("Planning and Optimisation", "MiniZinc, PDDL"),
    ("Tools", "Git, Docker, Linux (Ubuntu, NixOS), Anaconda, VS Code, "
              "Cursor, IntelliJ"),
    ("Languages", "English, Spanish, Japanese"),
]

# Section order. Rearrange or remove keys to change the resume.
LAYOUT = ["summary", "education", "ml_projects", "personal_projects",
          "skills", "experience"]

# ===
# RESUME LAYOUT
# ===

INK = colors.HexColor("#1a1a1a")
BODY = colors.HexColor("#333333")
MUTED = colors.HexColor("#555555")

STYLES = {
    "name": ParagraphStyle("Name", fontName="Helvetica-Bold", fontSize=22,
                           leading=26, alignment=TA_CENTER, textColor=INK,
                           spaceAfter=4),
    "contact": ParagraphStyle("Contact", fontName="Helvetica", fontSize=9.5,
                              leading=13, alignment=TA_CENTER, textColor=BODY),
    "section": ParagraphStyle("Section", fontName="Helvetica-Bold", fontSize=12,
                              leading=15, textColor=INK, spaceBefore=10,
                              spaceAfter=2),
    "title": ParagraphStyle("Title", fontName="Helvetica-Bold", fontSize=10.5,
                            leading=13.5, textColor=INK, spaceBefore=5),
    "org": ParagraphStyle("Org", fontName="Helvetica-Oblique", fontSize=9.5,
                          leading=12.5, textColor=MUTED, spaceAfter=1),
    "body": ParagraphStyle("Body", fontName="Helvetica", fontSize=10,
                           leading=13, textColor=BODY, spaceAfter=1),
    "bullet": ParagraphStyle("Bullet", fontName="Helvetica", fontSize=10,
                             leading=13, textColor=BODY, leftIndent=14,
                             bulletIndent=4, spaceAfter=1.5),
    "tech": ParagraphStyle("Tech", fontName="Helvetica", fontSize=9.5,
                           leading=12.5, textColor=MUTED, leftIndent=14,
                           spaceAfter=1),
}

SECTION_TITLES = {
    "summary": "SUMMARY",
    "education": "EDUCATION",
    "ml_projects": "MACHINE LEARNING AND DEEP LEARNING PROJECTS (MONASH COURSEWORK)",
    "personal_projects": "PERSONAL PROJECTS",
    "experience": "WORK EXPERIENCE",
    "skills": "SKILLS",
    "projects_brief": "PROJECTS",
}

# ===
# BUILD LOGIC
# ===

def plain(text, style):
    """Paragraph from plain text (escapes &, <, > so ReportLab doesn't choke)."""
    return Paragraph(escape(text), STYLES[style])


def section_heading(key):
    return [plain(SECTION_TITLES[key], "section"),
            HRFlowable(width="100%", thickness=1, color=INK,
                       spaceBefore=1, spaceAfter=3)]

def entry(item):
    """Flowables for one job/project/degree."""
    org_line = item["org"]
    if item.get("dates"):
        org_line = f"{org_line} | {item['dates']}" if org_line else item["dates"]
    flow = [plain(item["title"], "title"), plain(org_line, "org")]
    for line in item.get("lines", []):
        flow.append(plain(line, "body"))
    for b in item.get("bullets", []):
        flow.append(Paragraph(escape(b), STYLES["bullet"], bulletText="•"))
    if item.get("tech"):
        flow.append(plain(f"Tech: {item['tech']}", "tech"))
    return flow


def header():
    c = CONTACT
    line1 = (f"{escape(c['location'])}  |  {escape(c['phone'])}  |  "
             f"<link href='mailto:{c['email']}'>{escape(c['email'])}</link>")
    line2 = (f"<link href='https://{c['linkedin']}'>{escape(c['linkedin'])}</link>  |  "
             f"<link href='https://{c['github']}'>{escape(c['github'])}</link>")
    return [Paragraph(escape(NAME), STYLES["name"]),
            Paragraph(line1, STYLES["contact"]),
            Paragraph(line2, STYLES["contact"]),
            Paragraph(f"<i>{escape(AVAILABILITY)}</i>", STYLES["contact"]),
            Spacer(1, 4)]



def build_section(key):
    """Returns blocks; each block is kept on one page. The heading travels
    with the first block so it is never stranded at the bottom of a page."""
    blocks = []
    if key == "summary":
        blocks.append([plain(SUMMARY, "body")])
    elif key == "education":
        blocks += [entry(e) for e in EDUCATION]
    elif key == "ml_projects":
        blocks += [entry(e) for e in ML_PROJECTS]
    elif key == "personal_projects":
        blocks += [entry(e) for e in PERSONAL_PROJECTS]
    elif key == "experience":
        blocks += [entry(job) for job in EXPERIENCE]
    elif key == "skills":
        blocks.append([Paragraph(f"<b>{escape(label)}:</b> {escape(items)}",
                                 STYLES["body"]) for label, items in SKILLS])
    blocks[0] = section_heading(key) + blocks[0]
    return [KeepTogether(b) for b in blocks]

'''def find_todos(version):
    """Return every TODO string that would appear in this version."""
    texts = [AVAILABILITY, SUMMARY[version]]
    for key in LAYOUT[version]:
        groups = {"education": EDUCATION, "ml_projects": ML_PROJECTS,
                  "personal_projects": PERSONAL_PROJECTS,
                  "experience": [j for j in EXPERIENCE if version in j["versions"]]}
        for item in groups.get(key, []):
            texts += [item["title"], item["org"], item.get("dates", ""),
                      item.get("tech", "")]
            texts += item.get("lines", []) + item.get("bullets", [])
            texts += item.get("casual_bullets", [])
    return [t for t in texts if "TODO" in t]
'''

def create_resume(output_filename="emeka_anekwe_resume.pdf", strict=False):
    '''todos = []
    if todos:
        print(f"WARNING: {len(todos)} unfinished item(s):")
        for t in todos:
            print(f"  - {t}")
        if strict:
            sys.exit("Refusing to build with --strict. Fill in the TODOs first.")
    '''
    doc = SimpleDocTemplate(
        output_filename, pagesize=A4,
        leftMargin=0.7 * inch, rightMargin=0.7 * inch,
        topMargin=0.6 * inch, bottomMargin=0.6 * inch,
        title=f"{NAME.title()} - Resume", author=NAME.title(),
    )
    story = header()
    for key in LAYOUT:
        story += build_section(key)
    doc.build(story, onFirstPage=draw_footer, onLaterPages=draw_footer)
    print(f"Created {output_filename}")
    return output_filename

# ===
# EXTRA
# ===

'''def find_todos():
    """Return every TODO string that would appear in this version."""
    texts = [AVAILABILITY, SUMMARY]
    for item in EDUCATION + ML_PROJECTS + PERSONAL_PROJECTS + EXPERIENCE:
        texts += [item["title"], item["org"], item.get("dates", ""),
            item.get("tech", "")]
        texts += item.get("lines", []) + item.get("bullets", [])
    texts += [items for _, items in SKILLS]
    return [t for t in texts if "TODO" in t]
'''

FOOTER_TEXT = "I Built My Resume Using Python 3.15 and ReportLab 5.1.0"

def draw_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Times-Italic", 7.5)          # small text
    x = doc.pagesize[0] - doc.rightMargin   # aligned with the right margin
    y = 0.35 * inch                         # distance up from the bottom edge
    canvas.drawRightString(x, y, FOOTER_TEXT)
    canvas.restoreState()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build Emeka's resume PDF.")
    parser.add_argument("--out", default="resume_sb.pdf",
                        help="Output filename")
    parser.add_argument("--strict", action="store_true",
                        help="Refuse to build if any TODO remains")
    args = parser.parse_args()
    create_resume(args.out, args.strict)
