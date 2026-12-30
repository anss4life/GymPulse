# -*- coding: utf-8 -*-
"""
GymPulse - Project Dossier PDF Generator (Expanded Edition)
Produces a professional 60+ page academic dossier:
  Cover | Approval | Doc Control | TOC | Executive Summary |
  Chapter 1 BRD | Chapter 2 SRS | Chapter 3 Design | Chapter 4 Database |
  Chapter 5 Use Cases | Chapter 6 Testing | Chapter 7 Deployment & GitHub |
  Chapter 8 Screenshots (image + field-level description per screen) |
  Chapter 9 Conclusion | References | Appendix Glossary
"""
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    Image, PageBreak, NextPageTemplate, KeepTogether, HRFlowable
)
from reportlab.platypus.tableofcontents import TableOfContents
from PIL import Image as PILImage
import os

# ----------------------------------------------------------------------------
# Paths & constants
# ----------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_PDF = os.path.join(BASE_DIR, "GymPulse_Project_Dossier.pdf")

UNIVERSITY = "Punjab Tianjin University of Technology"
DEPARTMENT = "Department of Software Engineering & Technology"
DEGREE = "Bachelor of Science in Software Engineering (BSSE)"
SEMESTER = "Fall 2024 Semester"
STUDENT = "Anas Iqbal"
ROLL = "24-SET-067"
SECTION = "B"
PROJECT_TITLE = "GymPulse"
PROJECT_SUB = "Smart Gym Management System"
DOC_TYPES = "Business Requirement Document (BRD) & Software Requirements Specification (SRS)"
SUPERVISOR = "Engr. Project Supervisor, Department of Software Engineering"
SUBMITTED_TO = "Head of Department, Software Engineering & Technology"
DATE_STR = "December 2026"

SCREENSHOTS = [
    ("login page ss.png", "Login Page - Member & Admin Authentication"),
    ("sign up new member ss.png", "Sign Up - New Member Registration"),
    ("add member ss.png", "Add Member - Admin Member Enrolment"),
    ("members ss.png", "Members - Registered Members Directory"),
    ("Admin portal ss.png", "Admin Portal - Administrative Dashboard"),
    ("attendance ss.png", "Attendance - Member Check-In / Check-Out"),
    ("revenue plans ss.png", "Revenue Plans - Membership Plans & Pricing"),
    ("gym settings ss.png", "Gym Settings - System Configuration"),
    ("whatsapp alerts ss.png", "WhatsApp Alerts - Automated Notifications"),
]

# ----------------------------------------------------------------------------
# Styles
# ----------------------------------------------------------------------------
styles = getSampleStyleSheet()
NAVY = colors.HexColor("#12355B")
BLUE = colors.HexColor("#1F6FB2")
LIGHT = colors.HexColor("#EEF3F8")
ACCENT = colors.HexColor("#E8A33D")
GREY = colors.HexColor("#5A5A5A")
LINE = colors.HexColor("#C9D4DF")

def st(name, **kw):
    base = kw.pop("parent", styles["Normal"])
    return ParagraphStyle(name, parent=base, **kw)

S = {
    "cover_univ": st("cover_univ", fontName="Helvetica-Bold", fontSize=20, leading=26,
                     alignment=TA_CENTER, textColor=NAVY, spaceAfter=6),
    "cover_dept": st("cover_dept", fontName="Helvetica", fontSize=12, leading=16,
                     alignment=TA_CENTER, textColor=GREY, spaceAfter=4),
    "cover_title": st("cover_title", fontName="Helvetica-Bold", fontSize=30, leading=36,
                      alignment=TA_CENTER, textColor=NAVY, spaceAfter=10),
    "cover_sub": st("cover_sub", fontName="Helvetica-Oblique", fontSize=14, leading=20,
                    alignment=TA_CENTER, textColor=BLUE, spaceAfter=6),
    "cover_doc": st("cover_doc", fontName="Helvetica-Bold", fontSize=13, leading=18,
                    alignment=TA_CENTER, textColor=colors.black, spaceAfter=4),
    "cover_field": st("cover_field", fontName="Helvetica", fontSize=12, leading=20,
                      alignment=TA_CENTER, textColor=colors.black, spaceAfter=3),
    "cover_field_b": st("cover_field_b", fontName="Helvetica-Bold", fontSize=12, leading=20,
                        alignment=TA_CENTER, textColor=NAVY, spaceAfter=3),
    "h1": st("h1", fontName="Helvetica-Bold", fontSize=17, leading=22, textColor=NAVY,
             spaceBefore=14, spaceAfter=8, keepWithNext=1),
    "h2": st("h2", fontName="Helvetica-Bold", fontSize=13.5, leading=18, textColor=BLUE,
             spaceBefore=11, spaceAfter=6, keepWithNext=1),
    "h3": st("h3", fontName="Helvetica-Bold", fontSize=11.5, leading=15, textColor=colors.black,
             spaceBefore=9, spaceAfter=4, keepWithNext=1),
    "body": st("body", fontName="Helvetica", fontSize=10.5, leading=15.5, alignment=TA_JUSTIFY,
               spaceAfter=7),
    "body_i": st("body_i", fontName="Helvetica-Oblique", fontSize=10.5, leading=15.5,
                 alignment=TA_JUSTIFY, spaceAfter=7, textColor=GREY),
    "bullet": st("bullet", fontName="Helvetica", fontSize=10.5, leading=15,
                 alignment=TA_JUSTIFY, leftIndent=16, bulletIndent=6, spaceAfter=4),
    "bullet_b": st("bullet_b", fontName="Helvetica-Bold", fontSize=10.5, leading=15,
                   alignment=TA_JUSTIFY, leftIndent=16, bulletIndent=6, spaceAfter=4),
    "caption": st("caption", fontName="Helvetica-Oblique", fontSize=9.5, leading=13,
                  alignment=TA_CENTER, textColor=GREY, spaceBefore=4, spaceAfter=10),
    "small": st("small", fontName="Helvetica", fontSize=9, leading=12, textColor=GREY),
    "toc1": st("toc1", fontName="Helvetica-Bold", fontSize=11.5, leading=16, textColor=NAVY,
               leftIndent=6, spaceBefore=8),
    "toc2": st("toc2", fontName="Helvetica", fontSize=10, leading=14, textColor=colors.black,
               leftIndent=22, spaceBefore=3),
    "toc3": st("toc3", fontName="Helvetica-Oblique", fontSize=9.5, leading=13,
               textColor=GREY, leftIndent=38, spaceBefore=2),
    "cell": st("cell", fontName="Helvetica", fontSize=8.5, leading=11),
    "cell_b": st("cell_b", fontName="Helvetica-Bold", fontSize=8.5, leading=11),
    "cell_w": st("cell_w", fontName="Helvetica-Bold", fontSize=8.5, leading=11,
                 textColor=colors.white),
}

def P(text, style="body"):
    return Paragraph(text, S[style])

def B(text, style="bullet"):
    return Paragraph(text, S[style], bulletText="\u2022")

def HR(color=LINE, thick=1, sb=4, sa=6):
    return HRFlowable(width="100%", thickness=thick, color=color, spaceBefore=sb, spaceAfter=sa)

def spacer(h=8):
    return Spacer(1, h)

# ----------------------------------------------------------------------------
# Page furniture
# ----------------------------------------------------------------------------
def on_content_page(canv, doc):
    canv.saveState()
    w, h = LETTER
    canv.setFillColor(NAVY)
    canv.rect(0, h - 0.55 * inch, w, 0.55 * inch, stroke=0, fill=1)
    canv.setFillColor(colors.white)
    canv.setFont("Helvetica-Bold", 9)
    canv.drawString(0.9 * inch, h - 0.38 * inch, "GYMPULSE  |  SMART GYM MANAGEMENT SYSTEM")
    canv.setFont("Helvetica", 8)
    canv.drawRightString(w - 0.9 * inch, h - 0.38 * inch, "Project Dossier - BRD & SRS")
    canv.setStrokeColor(LINE)
    canv.setLineWidth(0.7)
    canv.line(0.9 * inch, 0.62 * inch, w - 0.9 * inch, 0.62 * inch)
    canv.setFillColor(GREY)
    canv.setFont("Helvetica", 8)
    canv.drawString(0.9 * inch, 0.48 * inch,
                    "%s  |  %s  |  Roll %s  |  Section %s" % (UNIVERSITY, STUDENT, ROLL, SECTION))
    canv.drawRightString(w - 0.9 * inch, 0.48 * inch, "Page %d" % doc.page)
    canv.restoreState()

def on_cover(canv, doc):
    canv.saveState()
    w, h = LETTER
    canv.setFillColor(NAVY)
    canv.rect(0, h - 1.1 * inch, w, 1.1 * inch, stroke=0, fill=1)
    canv.setFillColor(colors.white)
    canv.setFont("Helvetica-Bold", 12)
    canv.drawCentredString(w / 2, h - 0.55 * inch, UNIVERSITY.upper())
    canv.setFont("Helvetica", 9)
    canv.drawCentredString(w / 2, h - 0.8 * inch, DEPARTMENT.upper())
    canv.setFillColor(ACCENT)
    canv.rect(0, h - 1.18 * inch, w, 0.08 * inch, stroke=0, fill=1)
    canv.setFillColor(colors.black)
    canv.setFont("Helvetica", 8)
    canv.drawCentredString(w / 2, 0.45 * inch, "Confidential - Academic Project Submission")
    canv.restoreState()

# ----------------------------------------------------------------------------
# Document template with TOC support
# ----------------------------------------------------------------------------
class DossierDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style = flowable.style.name
            txt = flowable.getPlainText()
            if style == "h1":
                key = "h1-%s" % txt
                self.canv.bookmarkPage(key)
                self.canv.addOutlineEntry(txt, key, level=0, closed=False)
                self.notify("TOCEntry", (0, txt, self.page, key))
            elif style == "h2":
                key = "h2-%s" % txt
                self.canv.bookmarkPage(key)
                self.canv.addOutlineEntry(txt, key, level=1, closed=False)
                self.notify("TOCEntry", (1, txt, self.page, key))

# ============================================================================
# Content builders
# ============================================================================
def cover_flowables():
    fl = []
    # --- PTUT Logo + WhatsApp cover image at the top ---
    ptut_logo = Image("ptutt.png", width=0.95 * inch, height=0.95 * inch, hAlign="CENTER")
    wa_cover = Image("whatsapp_cover_image.jpeg", width=1.9 * inch, height=1.9 * inch * (503.0 / 526.0), hAlign="CENTER")
    fl.append(ptut_logo)
    fl.append(spacer(10))
    fl.append(wa_cover)
    fl.append(spacer(16))
    fl.append(P(UNIVERSITY, "cover_univ"))
    fl.append(P(DEPARTMENT, "cover_dept"))
    fl.append(HR(color=ACCENT, thick=2, sb=16, sa=16))
    fl.append(P(PROJECT_TITLE.upper(), "cover_title"))
    fl.append(P(PROJECT_SUB, "cover_sub"))
    fl.append(HR(color=LINE, thick=1, sb=10, sa=20))
    fl.append(P(DOC_TYPES.upper(), "cover_doc"))
    fl.append(spacer(24))
    fl.append(Table([
        [P("Student Name", "cover_field_b"), P(STUDENT, "cover_field")],
        [P("Roll Number", "cover_field_b"), P(ROLL, "cover_field")],
        [P("Section", "cover_field_b"), P(SECTION, "cover_field")],
        [P("Degree Program", "cover_field_b"), P(DEGREE, "cover_field")],
        [P("Semester", "cover_field_b"), P(SEMESTER, "cover_field")],
        [P("Project / Course", "cover_field_b"), P("GymPulse - Gym Management System (Capstone Project)", "cover_field")],
        [P("Submitted To", "cover_field_b"), P(SUBMITTED_TO, "cover_field")],
        [P("Supervisor", "cover_field_b"), P(SUPERVISOR, "cover_field")],
        [P("Date of Submission", "cover_field_b"), P(DATE_STR, "cover_field")],
    ], colWidths=[2.2 * inch, 4.2 * inch], style=TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, LINE),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 2),
    ])))
    fl.append(spacer(40))
    fl.append(P("This dossier presents the complete requirements engineering artefact for the "
                "GymPulse Smart Gym Management System. It comprises the Business Requirement "
                "Document (BRD), a detailed Software Requirements Specification (SRS), system and "
                "database design, use-case specifications, a testing and quality-assurance plan, a "
                "deployment guide, the GitHub repository link, and a gallery of live-application "
                "screenshots. The document has been prepared to satisfy the capstone project "
                "requirements of the Bachelor of Science in Software Engineering programme.", "body_i"))
    return fl

def approval_flowables():
    fl = []
    fl.append(P("Project Approval & Sign-Off", "h1"))
    fl.append(HR())
    fl.append(P("This dossier documents the complete requirements engineering lifecycle for the "
                "<b>GymPulse - Smart Gym Management System</b> capstone project. The Business "
                "Requirement Document (BRD) and Software Requirements Specification (SRS) presented "
                "herein define what the system must do, how it must perform, and the constraints "
                "under which it operates. The artefacts have been reviewed and are submitted for "
                "academic approval by the undersigned.", "body"))
    fl.append(spacer(10))
    fl.append(Table([
        [P("Role", "cell_b"), P("Name / Designation", "cell_b"), P("Signature", "cell_b"), P("Date", "cell_b")],
        [P("Project Supervisor", "cell"), P("", "cell"), P("", "cell"), P("", "cell")],
        [P("Head of Department", "cell"), P("", "cell"), P("", "cell"), P("", "cell")],
        [P("External Examiner", "cell"), P("", "cell"), P("", "cell"), P("", "cell")],
        [P("Student (Author)", "cell"), P(STUDENT + " - " + ROLL + ", Section " + SECTION, "cell"), P("", "cell"), P("", "cell")],
    ], colWidths=[1.5 * inch, 2.6 * inch, 1.6 * inch, 1.0 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ])))
    fl.append(spacer(14))
    fl.append(P("Approved for submission as a partial requirement for the award of the Bachelor of "
                "Science in Software Engineering degree at %s." % UNIVERSITY, "body_i"))
    return fl

def doccontrol_flowables():
    fl = []
    fl.append(P("Document Control & Revision History", "h1"))
    fl.append(HR())
    fl.append(P("This section records the version history of the dossier. All sections are maintained "
                "under version control in the project GitHub repository. Each revision is reviewed by "
                "the project supervisor before the next version is released.", "body"))
    fl.append(spacer(6))
    fl.append(Table([
        [P("Version", "cell_b"), P("Date", "cell_b"), P("Author", "cell_b"), P("Description of Changes", "cell_b"), P("Reviewed By", "cell_b")],
        [P("0.1", "cell"), P("Draft", "cell"), P(STUDENT, "cell"), P("Initial outline: BRD & SRS structure, chapter list, and cover design defined.", "cell"), P("Supervisor", "cell")],
        [P("0.3", "cell"), P("Draft", "cell"), P(STUDENT, "cell"), P("Business Requirement Document chapters 1.1-1.12 completed with stakeholders, scope, and business rules.", "cell"), P("Supervisor", "cell")],
        [P("0.6", "cell"), P("Draft", "cell"), P(STUDENT, "cell"), P("Software Requirements Specification: introduction, overall description, external interfaces, and system features drafted.", "cell"), P("Peer Review", "cell")],
        [P("0.8", "cell"), P("Draft", "cell"), P(STUDENT, "cell"), P("System design, database schema (DDL), use-case specifications, and testing plan added.", "cell"), P("Peer Review", "cell")],
        [P("1.0", "cell"), P(DATE_STR, "cell"), P(STUDENT, "cell"), P("Final dossier: deployment & GitHub section, screenshot gallery with field descriptions, conclusion, references, and glossary.", "cell"), P("HOD", "cell")],
    ], colWidths=[0.7 * inch, 0.9 * inch, 1.1 * inch, 2.9 * inch, 1.2 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ])))
    fl.append(spacer(10))
    fl.append(P("Distribution List: Project Supervisor, Head of Department, External Examiner, "
                "Student File.", "small"))
    fl.append(P("Classification: Internal Academic Use.", "small"))
    return fl

def toc_flowables():
    fl = []
    fl.append(P("Table of Contents", "h1"))
    fl.append(HR())
    toc = TableOfContents()
    toc.levelStyles = [S["toc1"], S["toc2"], S["toc3"]]
    toc.dotsMinLevel = 0
    fl.append(toc)
    return fl

def exec_summary_flowables():
    fl = []
    fl.append(P("Executive Summary", "h1"))
    fl.append(HR())
    fl.append(P("GymPulse is a comprehensive, web-based Smart Gym Management System designed to "
                "digitise and streamline the daily operations of a modern fitness centre. The system "
                "replaces manual, paper-based member registration, attendance tracking, membership "
                "billing, and administrative oversight with a unified, role-based application "
                "accessible to gym members, front-desk staff, and administrators through any modern "
                "web browser.", "body"))
    fl.append(P("The core problem addressed by GymPulse is the inefficiency and error-proneness of "
                "traditional gym administration. In most small and medium fitness centres, member "
                "data is recorded in physical registers or disjointed spreadsheets that are difficult "
                "to search, back up, or analyse. Attendance is logged manually on paper, making it "
                "nearly impossible to detect inactive members, measure peak-hour occupancy, or "
                "produce real-time reports. Membership plans, pricing, and expiry dates are tracked "
                "by hand, which leads to billing errors, missed renewals, and lost revenue. "
                "Communication with members relies on individual phone calls or WhatsApp messages, "
                "with no automation or audit trail. GymPulse consolidates all of these functions into "
                "a single secure platform featuring real-time dashboards, automated WhatsApp alerts, "
                "and role-based access control.", "body"))
    fl.append(P("This dossier presents the full requirements engineering artefact for GymPulse. It "
                "begins with a Business Requirement Document (BRD) that captures business objectives, "
                "the problem statement, scope, stakeholders, current and target processes, business "
                "rules, constraints, assumptions, and risks. It continues with a detailed Software "
                "Requirements Specification (SRS) covering the purpose, scope, definitions, overall "
                "description, external interface requirements, system features with full specifications, "
                "non-functional requirements with measurable metrics, and database requirements. "
                "Subsequent chapters document system architecture, database design (ERD and SQL DDL), "
                "detailed use-case specifications, a testing and quality-assurance plan, and a "
                "deployment guide. The dossier concludes with a gallery of live-application screenshots, "
                "each accompanied by a field-level description, followed by future enhancements, "
                "references, and a glossary.", "body"))
    fl.append(P("Key deliverables documented in this file:", "body"))
    fl.append(B("<b>Business Requirement Document (BRD)</b> - business objectives, problem statement, scope, stakeholders, processes, business rules, constraints, risks."))
    fl.append(B("<b>Software Requirements Specification (SRS)</b> - detailed functional and non-functional requirements, external interfaces, feature specifications."))
    fl.append(B("<b>System & Database Design</b> - layered architecture, technology stack, component decomposition, ERD, SQL schema, data dictionary."))
    fl.append(B("<b>Use Cases & Activity Flows</b> - actor-goal models with preconditions, basic and alternative flows, and exceptions for every major process."))
    fl.append(B("<b>Testing & Quality Assurance</b> - multi-level test strategy, detailed test cases, user acceptance criteria, defect lifecycle."))
    fl.append(B("<b>Deployment & GitHub</b> - deployment architecture, step-by-step rollout, rollback plan, repository link (to be inserted by the student), live application URL (to be inserted)."))
    fl.append(B("<b>Live Application Screenshots</b> - nine screenshots of the running web application, each with a field-level description and requirement traceability."))
    fl.append(HR())
    fl.append(P("Prepared and submitted by %s (Roll No. %s, Section %s), %s, %s." %
                (STUDENT, ROLL, SECTION, DEPARTMENT, UNIVERSITY), "body_i"))
    return fl

# ----------------------------------------------------------------------------
# CHAPTER 1 : BRD
# ----------------------------------------------------------------------------
def brd_flowables():
    fl = []
    fl.append(P("Chapter 1 - Business Requirement Document (BRD)", "h1"))
    fl.append(P("1.1 Introduction", "h2"))
    fl.append(P("The Business Requirement Document (BRD) captures the business-level needs that the "
                "GymPulse Smart Gym Management System must satisfy. It is written from the perspective "
                "of the business - the gym owners, managers, and front-desk staff - rather than from a "
                "technical implementation viewpoint. The BRD answers the fundamental questions of the "
                "project: what business problems the system must solve, what objectives it must achieve, "
                "who the stakeholders are, what is in and out of scope, and what rules and constraints "
                "govern the solution. It is the foundational artefact upon which the Software "
                "Requirements Specification (SRS) in Chapter 2 is built.", "body"))
    fl.append(P("GymPulse targets independent fitness centres and boutique gyms that currently manage "
                "member enrolment, attendance, membership billing, and staff coordination through "
                "disjointed paper registers, spreadsheets, and messaging applications. These manual "
                "processes are time-consuming, lack audit trails, and provide no real-time visibility "
                "into occupancy or revenue. GymPulse unifies these workflows into a secure, role-based "
                "web application that supports the complete member lifecycle from sign-up to renewal "
                "or deactivation.", "body"))

    fl.append(P("1.2 Business Objectives", "h2"))
    fl.append(P("The primary business objectives of GymPulse are listed below. Each objective is "
                "traceable to one or more functional requirements in the SRS.", "body"))
    fl.append(B("OBJ-01: Digitise the end-to-end member lifecycle - from sign-up and profile creation to membership renewal, expiry, and deactivation - eliminating paper registers."))
    fl.append(B("OBJ-02: Automate attendance recording through digital check-in and check-out, providing real-time occupancy and attendance history."))
    fl.append(B("OBJ-03: Manage membership and revenue plans with configurable pricing, duration, benefits, and automatic expiry tracking."))
    fl.append(B("OBJ-04: Enforce role-based access control so that members, front-desk staff, and administrators see only the functions relevant to their role."))
    fl.append(B("OBJ-05: Send automated WhatsApp alerts for membership expiry (7 days and 1 day before), payment reminders, and welcome messages, improving member retention."))
    fl.append(B("OBJ-06: Provide real-time dashboards and reports on active members, revenue, today's attendance, and expiring memberships for executive oversight."))
    fl.append(B("OBJ-07: Improve data security, integrity, and auditability compared with paper-based or spreadsheet-based records."))
    fl.append(B("OBJ-08: Reduce administrative overhead and operational cost for gym owners by automating repetitive tasks."))

    fl.append(P("1.3 Problem Statement", "h2"))
    fl.append(P("Most small and medium gyms rely on physical membership registers and Microsoft Excel "
                "sheets to track members, attendance, and payments. This creates the following "
                "business problems:", "body"))
    fl.append(B("Data inconsistency: Member details are duplicated or outdated across registers and spreadsheets, and there is no single source of truth."))
    fl.append(B("No real-time attendance: Management cannot know how many members are present at any given moment, which limits staffing and safety decisions."))
    fl.append(B("Revenue leakage: Expired memberships frequently go unnoticed, and payment reminders are sent late or not at all, resulting in lost revenue."))
    fl.append(B("Poor member experience: Members cannot easily check their current plan status, remaining validity, or upcoming expiry without visiting or calling the gym."))
    fl.append(B("Administrative burden: Front-desk staff spend hours each day reconciling attendance, updating registers, and chasing members manually."))
    fl.append(B("Lack of reporting: There is no dashboard to visualise trends in membership growth, revenue, or churn, hindering strategic planning."))
    fl.append(P("GymPulse addresses each of these problems by providing a centralised, automated, "
                "auditable, and accessible platform for gym administration.", "body"))

    fl.append(P("1.4 Scope of the System", "h2"))
    fl.append(P("1.4.1 In Scope", "h3"))
    fl.append(B("Member registration, profile management, and membership plan assignment."))
    fl.append(B("Administrative enrolment of new members through the Add Member screen, including ID, contact details, plan, and optional photo."))
    fl.append(B("A searchable, filterable directory of all registered members with plan and status information."))
    fl.append(B("Attendance check-in and check-out with date/time stamping and real-time occupancy updates."))
    fl.append(B("Membership / revenue plan creation, pricing, validity periods, benefits, activation, and deactivation."))
    fl.append(B("An administrative portal dashboard showing key statistics: active members, today's attendance, monthly revenue, and expiring memberships."))
    fl.append(B("Gym settings configuration, including gym name, contact information, working hours, and branding."))
    fl.append(B("WhatsApp integration for automated alerts: welcome messages, expiry reminders, and payment reminders."))
    fl.append(B("User authentication (login) and role-based access control for Member, Staff, and Admin roles."))
    fl.append(P("1.4.2 Out of Scope", "h3"))
    fl.append(B("Biometric or RFID hardware-based check-in (deferred to a future phase)."))
    fl.append(B("Online payment gateway integration - invoices are generated, but payment collection is assumed to be offline."))
    fl.append(B("Native mobile applications for iOS and Android - the system is a responsive web application."))
    fl.append(B("Multi-branch or franchise management - the system supports a single gym location."))
    fl.append(B("AI-based workout recommendations, diet planning, or class scheduling."))
    fl.append(B("Point-of-sale retail inventory for gym merchandise."))

    fl.append(P("1.5 Stakeholders", "h2"))
    fl.append(P("The following table identifies the stakeholders of GymPulse, their roles, and their "
                "primary interests in the system.", "body"))
    fl.append(Table([
        [P("Stakeholder", "cell_b"), P("Role / Responsibility", "cell_b"), P("Primary Interest in GymPulse", "cell_b")],
        [P("Gym Owner / Management", "cell"), P("Strategic decisions, budget approval, revenue oversight", "cell"), P("Revenue reports, executive dashboard, business growth metrics", "cell")],
        [P("Gym Manager / Administrator", "cell"), P("System configuration, member enrolment, staff oversight", "cell"), P("Admin portal, member management, gym settings, user accounts", "cell")],
        [P("Front Desk Staff", "cell"), P("Daily check-in/check-out, member queries, plan sales", "cell"), P("Attendance module, members directory, add-member form", "cell")],
        [P("Gym Members", "cell"), P("Self-registration, attendance, plan-status inquiry", "cell"), P("Login, sign-up, profile view, WhatsApp alerts", "cell")],
        [P("System Administrator / IT", "cell"), P("Deployment, hosting, backups, security, uptime", "cell"), P("GitHub repository, deployment guide, server health", "cell")],
        [P("Academic Supervisor / Examiner", "cell"), P("Project evaluation, requirement quality, academic rigour", "cell"), P("BRD, SRS, dossier completeness and quality", "cell")],
    ], colWidths=[1.5 * inch, 2.5 * inch, 2.8 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ])))

    fl.append(P("1.6 Business Processes", "h2"))
    fl.append(P("1.6.1 As-Is Process (Current Manual Process)", "h3"))
    fl.append(P("A prospective member visits the gym and completes a paper registration form. Front-desk "
                "staff transcribe the details into a physical register or a local spreadsheet. Attendance "
                "is marked by ticking a register each day, with no timestamp or verification. Membership "
                "plans, prices, and expiry dates are tracked in a separate sheet, and staff call or "
                "message members individually to remind them of expiring memberships or overdue payments. "
                "At month-end, reports are produced by manually consolidating several sheets. This process "
                "is slow, error-prone, and provides no real-time visibility into occupancy, revenue, or "
                "member engagement.", "body"))
    fl.append(P("1.6.2 To-Be Process (With GymPulse)", "h3"))
    fl.append(B("New members sign up online via the Sign Up screen, or are enrolled by staff through the Add Member screen."))
    fl.append(B("Member data is stored in a central database with plan, validity, and contact details, forming a single source of truth."))
    fl.append(B("Members check in and out digitally; attendance is recorded with precise timestamps and reflected on the dashboard immediately."))
    fl.append(B("Administrators view a real-time dashboard showing active members, today's attendance, monthly revenue, and memberships expiring soon."))
    fl.append(B("The system sends automated WhatsApp alerts for welcome, expiry (7 and 1 day prior), and payment reminders."))
    fl.append(B("Administrators configure gym settings and manage revenue plans from a single admin portal."))

    fl.append(P("1.7 Business-Level Functional Requirements", "h2"))
    fl.append(P("The following business-level functional requirements capture what the system must do "
                "from the business perspective. Each is elaborated in the SRS (Chapter 2).", "body"))
    fl.append(Table([
        [P("ID", "cell_b"), P("Requirement", "cell_b"), P("Priority", "cell_b"), P("Business Rationale", "cell_b")],
        [P("BR-F01", "cell"), P("User authentication with role-based login (Member, Staff, Admin).", "cell"), P("High", "cell"), P("Secure access and separation of duties.", "cell")],
        [P("BR-F02", "cell"), P("Member registration and self-service profile management.", "cell"), P("High", "cell"), P("Centralised member database.", "cell")],
        [P("BR-F03", "cell"), P("Admin can add and enrol new members.", "cell"), P("High", "cell"), P("Front-desk onboarding of walk-in members.", "cell")],
        [P("BR-F04", "cell"), P("Member directory with search and status/plan filter.", "cell"), P("High", "cell"), P("Rapid member lookup and verification.", "cell")],
        [P("BR-F05", "cell"), P("Attendance check-in and check-out with timestamps.", "cell"), P("High", "cell"), P("Real-time occupancy and attendance history.", "cell")],
        [P("BR-F06", "cell"), P("Membership / revenue plans with pricing, duration, and validity.", "cell"), P("High", "cell"), P("Structured billing and plan lifecycle management.", "cell")],
        [P("BR-F07", "cell"), P("Admin portal dashboard with key statistics.", "cell"), P("Medium", "cell"), P("Executive oversight and reporting.", "cell")],
        [P("BR-F08", "cell"), P("Gym settings configuration (name, contact, hours, branding).", "cell"), P("Medium", "cell"), P("Branding and operational configuration.", "cell")],
        [P("BR-F09", "cell"), P("Automated WhatsApp alerts for expiry and payments.", "cell"), P("Medium", "cell"), P("Member engagement and timely renewals.", "cell")],
        [P("BR-F10", "cell"), P("Reports on members, attendance, and revenue.", "cell"), P("Medium", "cell"), P("Business intelligence and decision support.", "cell")],
    ], colWidths=[0.6 * inch, 2.9 * inch, 0.8 * inch, 2.5 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(spacer(6))

    fl.append(P("1.8 Business-Level Non-Functional Requirements", "h2"))
    fl.append(Table([
        [P("ID", "cell_b"), P("Category", "cell_b"), P("Requirement", "cell_b")],
        [P("BR-NF01", "cell"), P("Usability", "cell"), P("Intuitive UI usable by non-technical front-desk staff with minimal training (under two hours).", "cell")],
        [P("BR-NF02", "cell"), P("Reliability", "cell"), P("System available during all gym operating hours; data backed up daily.", "cell")],
        [P("BR-NF03", "cell"), P("Security", "cell"), P("Role-based access control; member contact and payment data protected from unauthorised access.", "cell")],
        [P("BR-NF04", "cell"), P("Performance", "cell"), P("Pages load within three seconds; member check-in processed in under two seconds.", "cell")],
        [P("BR-NF05", "cell"), P("Scalability", "cell"), P("Supports up to 5,000 members and 50 concurrent users without degradation.", "cell")],
        [P("BR-NF06", "cell"), P("Maintainability", "cell"), P("Modular code, documented database schema, and version control via GitHub.", "cell")],
    ], colWidths=[0.7 * inch, 1.2 * inch, 4.9 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(spacer(6))

    fl.append(P("1.9 Business Rules", "h2"))
    fl.append(B("BR-R01: A member must have an active, non-expired membership plan before the system permits a check-in."))
    fl.append(B("BR-R02: Only users with the Admin role can add members, modify gym settings, or create/delete revenue plans."))
    fl.append(B("BR-R03: A revenue plan cannot be deleted if any active member is currently subscribed to it."))
    fl.append(B("BR-R04: WhatsApp expiry alerts are triggered automatically seven days and one day before a membership expires."))
    fl.append(B("BR-R05: Attendance records are immutable once the day ends; no back-dating or editing of past check-in/check-out times is permitted."))
    fl.append(B("BR-R06: Each member is assigned exactly one active membership plan at any given time."))
    fl.append(B("BR-R07: Member contact details (phone and email) must be unique within the system to prevent duplicate accounts."))
    fl.append(B("BR-R08: Deactivated members retain their historical attendance and payment records for audit purposes (soft delete only)."))

    fl.append(P("1.10 Constraints", "h2"))
    fl.append(B("The initial release supports a single gym location; multi-branch or franchise management is deferred."))
    fl.append(B("The solution is a web application hosted on a cloud or traditional server and accessed through desktop, tablet, or mobile browsers."))
    fl.append(B("WhatsApp alerts depend on the availability and credentials of a third-party WhatsApp Business API or messaging gateway."))
    fl.append(B("Development is constrained to one academic semester, with a defined capstone-project timeline."))

    fl.append(P("1.11 Assumptions & Dependencies", "h2"))
    fl.append(B("Reliable internet connectivity is available at the gym premises for staff and members."))
    fl.append(B("Members possess mobile numbers capable of receiving WhatsApp messages."))
    fl.append(B("Payments are collected offline at the front desk; the system generates invoices but does not process online payments in v1.0."))
    fl.append(B("Third-party WhatsApp gateway credentials and sender ID are provided by the gym owner."))

    fl.append(P("1.12 Risks & Mitigation", "h2"))
    fl.append(Table([
        [P("Risk", "cell_b"), P("Likelihood", "cell_b"), P("Impact", "cell_b"), P("Mitigation Strategy", "cell_b")],
        [P("WhatsApp gateway downtime or API failure", "cell"), P("Medium", "cell"), P("Medium", "cell"), P("Implement a retry queue and fallback to SMS/email; log all failed attempts.", "cell")],
        [P("Accidental data loss or corruption", "cell"), P("Low", "cell"), P("High", "cell"), P("Schedule automated daily database backups and test restore procedures.", "cell")],
        [P("Low staff adoption or resistance to change", "cell"), P("Medium", "cell"), P("High", "cell"), P("Conduct hands-on training sessions and provide an intuitive, simple UI.", "cell")],
        [P("Scope creep during development", "cell"), P("Medium", "cell"), P("Medium", "cell"), P("Enforce strict change control; all scope changes require BRD re-sign-off.", "cell")],
        [P("Third-party WhatsApp pricing changes", "cell"), P("Low", "cell"), P("Medium", "cell"), P("Monitor gateway pricing and budget for messaging costs; negotiate bulk rates.", "cell")],
    ], colWidths=[2.0 * inch, 0.9 * inch, 0.8 * inch, 3.1 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(spacer(6))
    fl.append(P("1.13 BRD Summary & Traceability Basis", "h2"))
    fl.append(P("The BRD establishes the business case and high-level requirements for GymPulse. Each "
                "business requirement (BR-Fxx) maps to one or more detailed system features in the SRS "
                "(Chapter 2), and each SRS feature maps to test cases (Chapter 6). This traceability "
                "ensures that the delivered system satisfies the documented business needs and can be "
                "verified objectively during user acceptance testing.", "body"))
    fl.append(PageBreak())
    return fl

# ----------------------------------------------------------------------------
# CHAPTER 2 : SRS
# ----------------------------------------------------------------------------
def srs_flowables():
    fl = []
    fl.append(P("Chapter 2 - Software Requirements Specification (SRS)", "h1"))
    fl.append(P("2.1 Introduction", "h2"))
    fl.append(P("2.1.1 Purpose", "h3"))
    fl.append(P("This Software Requirements Specification (SRS) provides a detailed technical "
                "description of the GymPulse Smart Gym Management System. It is intended for software "
                "developers, testers, the academic supervisor, and the external examiner. The SRS "
                "specifies what the software must do (functional requirements), how well it must do it "
                "(non-functional requirements), the interfaces it must support, and the constraints "
                "under which it must operate. It translates the business needs captured in the BRD "
                "(Chapter 1) into implementable software requirements and serves as the contractual "
                "basis between the client (gym management) and the development team.", "body"))
    fl.append(P("2.1.2 Scope", "h3"))
    fl.append(P("The SRS covers the complete web-based GymPulse application, including user "
                "authentication, member registration and management, attendance tracking, revenue "
                "plans, the administrative portal, gym settings, and WhatsApp alerting. Explicitly "
                "excluded from v1.0 are biometric/RFID hardware, online payment gateways, native mobile "
                "applications, multi-branch support, and AI-based features, all of which are deferred "
                "to future releases documented in Chapter 9.", "body"))
    fl.append(P("2.1.3 Definitions, Acronyms & Abbreviations", "h3"))
    fl.append(Table([
        [P("Term / Acronym", "cell_b"), P("Definition", "cell_b")],
        [P("BRD", "cell"), P("Business Requirement Document - captures business needs and objectives.", "cell")],
        [P("SRS", "cell"), P("Software Requirements Specification - detailed technical requirements.", "cell")],
        [P("ERD", "cell"), P("Entity-Relationship Diagram - models data entities and relationships.", "cell")],
        [P("DDL", "cell"), P("Data Definition Language - SQL used to define database schema.", "cell")],
        [P("UAT", "cell"), P("User Acceptance Testing - validation performed by end users.", "cell")],
        [P("API", "cell"), P("Application Programming Interface - enables software-to-software communication.", "cell")],
        [P("RBAC", "cell"), P("Role-Based Access Control - permissions granted according to user role.", "cell")],
        [P("UI / UX", "cell"), P("User Interface / User Experience - the front-end and its usability.", "cell")],
        [P("SDLC", "cell"), P("Software Development Life Cycle - the process of building software.", "cell")],
        [P("RPO", "cell"), P("Recovery Point Objective - maximum acceptable data loss measured in time.", "cell")],
        [P("GH", "cell"), P("GitHub - cloud-based Git repository hosting service used for version control.", "cell")],
    ], colWidths=[1.4 * inch, 5.4 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))

    fl.append(P("2.2 Overall Description", "h2"))
    fl.append(P("2.2.1 Product Perspective", "h3"))
    fl.append(P("GymPulse is a standalone web application with a browser-based frontend, a server-side "
                "backend exposing a RESTful API, and a relational database. It integrates externally "
                "with a WhatsApp messaging gateway for outbound alerts. The system is deployed on a "
                "web server and accessed through desktop, tablet, or mobile browsers. No client-side "
                "installation is required beyond a modern web browser.", "body"))
    fl.append(P("2.2.2 User Classes & Characteristics", "h3"))
    fl.append(Table([
        [P("User Class", "cell_b"), P("Characteristics", "cell_b"), P("Primary Goals", "cell_b")],
        [P("Administrator", "cell"), P("Full system access; configures the gym, users, plans, and settings.", "cell"), P("Manage members, plans, settings, and view reports.", "cell")],
        [P("Front Desk Staff", "cell"), P("Operational access; performs daily check-in/check-out and member enrolment.", "cell"), P("Mark attendance, add members, assist members at reception.", "cell")],
        [P("Member", "cell"), P("Self-service access to their own profile, plan, and attendance history.", "cell"), P("Sign up, view plan status, check attendance, receive alerts.", "cell")],
        [P("System (Automated)", "cell"), P("Non-human actor that triggers scheduled WhatsApp alerts.", "cell"), P("Send expiry and payment reminders without manual intervention.", "cell")],
    ], colWidths=[1.4 * inch, 2.7 * inch, 2.7 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(P("2.2.3 Operating Environment", "h3"))
    fl.append(B("Web browsers: Google Chrome, Microsoft Edge, Mozilla Firefox, Apple Safari (latest two versions)."))
    fl.append(B("Client devices: desktop, laptop, tablet, and mobile phone using a responsive web layout."))
    fl.append(B("Client operating systems: Windows, macOS, Linux, Android, iOS (at the browser level)."))
    fl.append(B("Connectivity: broadband or Wi-Fi at the gym premises; mobile data for members accessing remotely."))
    fl.append(P("2.2.4 Design & Implementation Constraints", "h3"))
    fl.append(B("The user interface must be responsive and mobile-friendly across all supported devices."))
    fl.append(B("Role-based access control must be enforced at both the UI layer and the API layer."))
    fl.append(B("WhatsApp alerts must be delivered through a third-party API/gateway, not via direct WhatsApp client automation."))
    fl.append(B("All data must be persisted in a relational database with regular, automated backups."))

    fl.append(P("2.3 External Interface Requirements", "h2"))
    fl.append(P("2.3.1 User Interfaces", "h3"))
    fl.append(B("Login page: username/email and password fields with role selection and a sign-in action."))
    fl.append(B("Sign Up page: new-member registration form collecting personal, contact, and plan details."))
    fl.append(B("Add Member page: administrative form to enrol a member with ID, phone, plan, and optional photo."))
    fl.append(B("Members page: searchable directory listing all registered members with plan and status."))
    fl.append(B("Admin Portal page: dashboard with statistics cards and navigation to all admin functions."))
    fl.append(B("Attendance page: check-in/check-out interface showing member and timestamp."))
    fl.append(B("Revenue Plans page: table of membership plans with pricing, duration, and activation controls."))
    fl.append(B("Gym Settings page: configuration form for gym name, contact, working hours, and branding."))
    fl.append(B("WhatsApp Alerts page: alert templates, recipient logs, and delivery status."))
    fl.append(P("All interfaces share a consistent navy-blue, white, and amber theme with clear "
                "navigation, responsive data tables, inline form validation, and descriptive error messages.", "body"))
    fl.append(P("2.3.2 Hardware Interfaces", "h3"))
    fl.append(B("Standard keyboard, mouse, touchscreen, and optional barcode/ID scanner (future enhancement)."))
    fl.append(B("Server: minimum 2 CPU cores, 4 GB RAM, 50 GB storage, and a broadband network connection."))
    fl.append(P("2.3.3 Software Interfaces", "h3"))
    fl.append(P("Web server (Nginx or Apache), application runtime (Node.js / PHP / Python at the student's "
                "discretion), relational database (MySQL or PostgreSQL), and a WhatsApp Business API or "
                "messaging gateway.", "body"))
    fl.append(P("2.3.4 Communications Interfaces", "h3"))
    fl.append(B("HTTP/HTTPS for all client-to-server communication."))
    fl.append(B("RESTful JSON API between the frontend and the backend application."))
    fl.append(B("HTTPS/SMPS to the WhatsApp gateway for outbound alert messages."))

    fl.append(P("2.4 System Features (Detailed Functional Requirements)", "h2"))
    fl.append(P("Each feature below is specified with its description, priority, inputs, outputs, "
                "preconditions, postconditions, business logic, and exception handling. Screens referenced "
                "correspond to the images in Chapter 8.", "body"))

    def feature(num, name, desc, priority, inputs, outputs, pre, post, logic, exc, screen):
        fl.append(P("2.4.%s %s" % (num, name), "h3"))
        fl.append(P("<b>Description:</b> %s" % desc, "body"))
        fl.append(P("<b>Priority:</b> %s" % priority, "body"))
        fl.append(P("<b>Related Screen:</b> %s" % screen, "body"))
        fl.append(P("<b>Inputs:</b> %s" % inputs, "body"))
        fl.append(P("<b>Outputs:</b> %s" % outputs, "body"))
        fl.append(P("<b>Preconditions:</b> %s" % pre, "body"))
        fl.append(P("<b>Postconditions:</b> %s" % post, "body"))
        fl.append(P("<b>Business Logic:</b> %s" % logic, "body"))
        fl.append(P("<b>Exceptions:</b> %s" % exc, "body"))
        fl.append(spacer(5))

    feature("1", "User Authentication & Role-Based Access Control",
            "Users authenticate with a username/email and password. On success, a session is created and "
            "the user is redirected to the role-appropriate dashboard. Passwords are stored hashed and "
            "sessions expire after a period of inactivity.",
            "High", "Username/email, password, selected role.",
            "Authenticated session, role-based dashboard, access token, audit log entry.",
            "User account exists in the users table; credentials correct.",
            "Session established; subsequent requests are authorised according to the user's role.",
            "Validate credentials against the users table; issue a time-bound session; enforce RBAC on every route and API endpoint.",
            "Invalid credentials rejected with an error message; locked account after repeated failures; session timeout redirects to login.",
            "Login page")
    feature("2", "Member Registration (Self-Service Sign Up)",
            "A prospective member registers by completing a sign-up form with personal details, contact "
            "information, identification number, and a selected membership plan. The system creates a "
            "member record and a linked user account with 'Pending' status.",
            "High", "Full name, email, phone, CNIC/ID, date of birth, plan selection, optional photo.",
            "Member account created with 'Pending' status; membership start and expiry dates computed; welcome WhatsApp sent; confirmation shown to user.",
            "Sign Up screen is publicly accessible; at least one active plan exists in the plans catalogue.",
            "Member record persisted; user account created with 'member' role; welcome alert queued.",
            "Validate that email and phone are unique; assign the selected plan; compute expiry = start date + plan duration; create linked user account.",
            "Duplicate email or phone rejected; invalid plan selection rejected; missing mandatory fields flagged inline.",
            "Sign Up page")
    feature("3", "Add Member (Administrative Enrolment)",
            "An administrator or front-desk staff member enrols a new member directly on behalf of the "
            "gym, entering member details and assigning a membership plan and start date.",
            "High", "Member details, plan, start date, enrolling staff user ID.",
            "Member record created with active membership; entry added to the members directory; enrolment logged.",
            "User is authenticated with Admin or Staff role; at least one active plan exists.",
            "New member appears in the directory; linked user account created; welcome alert queued.",
            "Only Admin/Staff may access this feature; the selected plan must exist and be active; member phone/email validated for uniqueness.",
            "Access denied for non-authorised roles; duplicate contact details rejected; inactive plan cannot be assigned.",
            "Add Member page")
    feature("4", "Members Directory",
            "A searchable and filterable listing of all registered members, showing name, phone, plan, "
            "status, and expiry date. Authorised users can view or edit a member profile.",
            "High", "Search keyword, plan filter, status filter, page number.",
            "Paginated member list; option to open a member profile for viewing or editing.",
            "User is authenticated; member records exist in the database.",
            "Filtered results returned; profile edits persisted with an audit timestamp.",
            "Soft-delete is used instead of hard deletion; all changes to member records are logged with timestamp and user ID.",
            "No matching members returns an empty-state message; search is case-insensitive.",
            "Members page")
    feature("5", "Attendance Check-In / Check-Out",
            "A member or staff member records attendance by checking a member in or out. The system "
            "stores a timestamped attendance record and updates real-time occupancy.",
            "High", "Member ID, check-in or check-out action, system timestamp.",
            "Attendance record saved; dashboard occupancy updated; confirmation shown.",
            "Member exists and has an active, non-expired membership plan.",
            "Attendance record persisted; today's attendance count incremented/decremented.",
            "Verify the member's plan is active before permitting check-in; only one active session per member at a time; check-out requires a prior check-in for the day.",
            "Check-in blocked if membership is expired (renewal prompted); duplicate check-in for the same day prevented.",
            "Attendance page")
    feature("6", "Revenue / Membership Plans Management",
            "An administrator creates, edits, prices, activates, and deactivates membership plans that "
            "define duration, cost, and benefits.",
            "High", "Plan name, duration in days, price, benefits text, active status.",
            "Plan catalogue updated; new plan becomes assignable to members; changes reflected in pricing views.",
            "User is authenticated with Admin role.",
            "Plan created/updated in the plans table; existing subscribers unaffected by price changes to active plans.",
            "A plan cannot be deleted while any active member is subscribed to it; expiry for new members is computed as start date plus plan duration.",
            "Deletion refused with a message listing affected members; invalid price or duration rejected.",
            "Revenue Plans page")
    feature("7", "Admin Portal Dashboard",
            "An executive dashboard displaying key gym statistics: total and active members, today's "
            "attendance, monthly revenue, and memberships expiring within the next 7 days.",
            "Medium", "Optional date-range filter, role-based data visibility.",
            "Statistics cards, summary charts, and a recent-activity list rendered on screen.",
            "User is authenticated with Admin role; attendance, member, and payment data exist.",
            "Dashboard aggregates current data from the members, attendance, plans, and payments tables.",
            "Figures are computed in real time (or from a frequently refreshed materialised view) and reflect only data the user is authorised to see.",
            "No data to display shows an empty-state graphic rather than an error.",
            "Admin Portal page")
    feature("8", "Gym Settings Configuration",
            "An administrator configures organisation-level details: gym name, contact information, "
            "operating hours, and branding used across the application and in WhatsApp messages.",
            "Medium", "Setting key/value pairs, optional logo image upload.",
            "Gym profile updated; new name and branding reflected in the UI and in outgoing WhatsApp message templates.",
            "User is authenticated with Admin role.",
            "GymSetting table updated with new key/value pairs; change recorded with timestamp and user ID.",
            "Only Admin may modify settings; each change is auditable.",
            "Invalid email or phone format rejected; logo file type/size validated before upload.",
            "Gym Settings page")
    feature("9", "WhatsApp Alerts (Automated Notifications)",
            "The system automatically sends WhatsApp messages using configurable templates: welcome on "
            "registration, expiry reminders at 7 days and 1 day before expiry, and payment reminders.",
            "Medium", "Member phone number, template type, trigger event (expiry/payment/sign-up).",
            "Message transmitted via the WhatsApp gateway; delivery logged in the AlertLog table.",
            "WhatsApp gateway credentials configured; member has a valid phone number; trigger event occurred.",
            "AlertLog entry created with recipient, template, timestamp, and delivery status.",
            "Messages are sent asynchronously with a retry queue on failure; members may opt out; all attempts are logged for audit.",
            "Gateway failure retried up to N times then flagged; invalid phone numbers logged as undelivered.",
            "WhatsApp Alerts page")

    fl.append(P("2.5 Non-Functional Requirements", "h2"))
    fl.append(P("The following non-functional qualities constrain the design and are verified during "
                "testing (Chapter 6).", "body"))
    fl.append(Table([
        [P("ID", "cell_b"), P("Category", "cell_b"), P("Requirement", "cell_b"), P("Measurable Metric", "cell_b")],
        [P("SRS-NF01", "cell"), P("Performance", "cell"), P("Page load time under three seconds; check-in processed in under two seconds.", "cell"), P("< 3 s / < 2 s", "cell")],
        [P("SRS-NF02", "cell"), P("Availability", "cell"), P("System available during all gym operating hours.", "cell"), P("99% uptime", "cell")],
        [P("SRS-NF03", "cell"), P("Security", "cell"), P("RBAC enforced on UI and API; HTTPS in transit; passwords hashed at rest.", "cell"), P("OWASP baseline", "cell")],
        [P("SRS-NF04", "cell"), P("Reliability", "cell"), P("Daily automated backup; data recoverable to within 24 hours.", "cell"), P("24 h RPO", "cell")],
        [P("SRS-NF05", "cell"), P("Scalability", "cell"), P("Supports up to 5,000 members and 50 concurrent users.", "cell"), P("5,000 members", "cell")],
        [P("SRS-NF06", "cell"), P("Usability", "cell"), P("Intuitive UI; front-desk staff productive within two hours of training.", "cell"), P("< 2 h training", "cell")],
        [P("SRS-NF07", "cell"), P("Maintainability", "cell"), P("Modular code, documented schema, version-controlled in GitHub.", "cell"), P("GitHub / docs", "cell")],
        [P("SRS-NF08", "cell"), P("Portability", "cell"), P("Runs on Windows or Linux servers; all modern browsers supported.", "cell"), P("Cross-platform", "cell")],
    ], colWidths=[0.7 * inch, 1.1 * inch, 3.3 * inch, 1.7 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(spacer(6))

    fl.append(P("2.6 Database Requirements", "h2"))
    fl.append(P("GymPulse persists data in a relational database. The schema is normalised to third "
                "normal form (3NF), uses foreign keys for referential integrity, applies soft deletes "
                "for auditability, and indexes lookup columns (email, phone, member ID) for query "
                "performance. Stored data includes users, members, plans, attendance, payments, gym "
                "settings, and alert logs.", "body"))
    fl.append(P("2.7 Logical Data Model (Entity-Relationship Overview)", "h3"))
    fl.append(B("<b>User</b> - system credentials and role (Admin, Staff, Member)."))
    fl.append(B("<b>Member</b> - gym member profile linked to a User and a Plan."))
    fl.append(B("<b>Plan</b> - membership/revenue plan (name, duration, price, benefits, active flag)."))
    fl.append(B("<b>Attendance</b> - timestamped check-in/check-out records linked to a Member."))
    fl.append(B("<b>Payment</b> - fee payments/invoices linked to a Member and a Plan."))
    fl.append(B("<b>GymSetting</b> - key/value configuration for the gym (name, contact, hours, branding)."))
    fl.append(B("<b>AlertLog</b> - log of WhatsApp alerts sent to members (recipient, template, timestamp, status)."))
    fl.append(B("Key relationships: Member 1:N Attendance; Plan 1:N Member; User 1:1 Member; Member N:1 Plan."))
    fl.append(PageBreak())
    return fl

# ----------------------------------------------------------------------------
# CHAPTER 3 : DESIGN
# ----------------------------------------------------------------------------
def design_flowables():
    fl = []
    fl.append(P("Chapter 3 - System Design & Architecture", "h1"))
    fl.append(P("3.1 Architectural Overview", "h2"))
    fl.append(P("GymPulse follows a layered, three-tier architecture that separates presentation, "
                "application logic, and data storage. This separation of concerns improves "
                "testability, maintainability, and the ability to replace or upgrade individual tiers "
                "without affecting the others.", "body"))
    fl.append(B("<b>Presentation Tier:</b> A responsive HTML5/CSS3/JavaScript frontend with role-based "
                "navigation, validated forms, and data tables. Rendered entirely in the browser."))
    fl.append(B("<b>Application Tier:</b> A RESTful API and business-logic layer handling authentication, "
                "session management, RBAC enforcement, data access, and the WhatsApp gateway client."))
    fl.append(B("<b>Data Tier:</b> A relational database (MySQL or PostgreSQL) with a normalised schema, "
                "indexes, constraints, and scheduled backup jobs."))
    fl.append(P("Communication between the frontend and the application tier occurs over HTTPS using a "
                "RESTful JSON API. The application tier connects to the database and, for alerts, to the "
                "external WhatsApp messaging gateway.", "body"))
    fl.append(P("3.2 Technology Stack", "h2"))
    fl.append(Table([
        [P("Layer", "cell_b"), P("Technology", "cell_b"), P("Purpose", "cell_b")],
        [P("Frontend", "cell"), P("HTML5, CSS3, JavaScript (Bootstrap or Tailwind CSS)", "cell"), P("Responsive user interface", "cell")],
        [P("Backend", "cell"), P("Node.js / PHP / Python (at the student's discretion)", "cell"), P("REST API and business logic", "cell")],
        [P("Database", "cell"), P("MySQL or PostgreSQL", "cell"), P("Relational data storage", "cell")],
        [P("Authentication", "cell"), P("JWT tokens or server-side sessions", "cell"), P("Secure login and RBAC", "cell")],
        [P("Messaging", "cell"), P("WhatsApp Business API / messaging gateway", "cell"), P("Automated alerts", "cell")],
        [P("Version Control", "cell"), P("Git and GitHub", "cell"), P("Source code, history, and CI", "cell")],
        [P("Hosting / Deployment", "cell"), P("Cloud VPS or shared hosting (Heroku, AWS, cPanel, etc.)", "cell"), P("Production deployment", "cell")],
    ], colWidths=[1.3 * inch, 2.7 * inch, 2.8 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(P("3.3 Component Decomposition", "h2"))
    fl.append(B("Authentication Module - login, logout, session management, role-based access control."))
    fl.append(B("Member Management Module - self-service sign-up, administrative add-member, directory, profiles."))
    fl.append(B("Attendance Module - check-in/check-out, attendance logs, occupancy reports."))
    fl.append(B("Plans Module - plan create/read/update/delete, pricing, validity and expiry calculation."))
    fl.append(B("Admin Portal Module - dashboard, statistics, user and system oversight."))
    fl.append(B("Settings Module - gym configuration, contact details, working hours, branding."))
    fl.append(B("Notification Module - WhatsApp alert templates, triggers, and delivery logs."))
    fl.append(PageBreak())
    return fl

# ----------------------------------------------------------------------------
# CHAPTER 4 : DATABASE
# ----------------------------------------------------------------------------
def database_flowables():
    fl = []
    fl.append(P("Chapter 4 - Database Design", "h1"))
    fl.append(P("4.1 Entity Relationship Summary", "h2"))
    fl.append(P("The logical data model comprises seven core entities. The table below lists each entity, "
                "its key attributes, and its principal relationships.", "body"))
    fl.append(Table([
        [P("Entity", "cell_b"), P("Key Attributes", "cell_b"), P("Principal Relationships", "cell_b")],
        [P("User", "cell"), P("user_id, username, email, password_hash, role, created_at", "cell"), P("1:1 Member", "cell")],
        [P("Member", "cell"), P("member_id, user_id, full_name, phone, cnic, join_date, photo, status", "cell"), P("N:1 Plan; 1:N Attendance", "cell")],
        [P("Plan", "cell"), P("plan_id, name, duration_days, price, benefits, is_active", "cell"), P("1:N Member", "cell")],
        [P("Attendance", "cell"), P("attendance_id, member_id, check_in, check_out, att_date", "cell"), P("N:1 Member", "cell")],
        [P("Payment", "cell"), P("payment_id, member_id, plan_id, amount, paid_on, status", "cell"), P("N:1 Member; N:1 Plan", "cell")],
        [P("GymSetting", "cell"), P("setting_key, setting_value, updated_at", "cell"), P("Standalone configuration", "cell")],
        [P("AlertLog", "cell"), P("log_id, member_id, template, sent_on, status", "cell"), P("N:1 Member", "cell")],
    ], colWidths=[1.0 * inch, 3.3 * inch, 2.5 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0,  0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(P("4.2 Physical Schema (SQL DDL)", "h2"))
    fl.append(P("The following DDL creates the core tables with primary keys, foreign keys, constraints, "
                "and suitable data types. It is representative of the schema implemented in GymPulse.", "body"))
    sql = [
        "-- Users (system accounts with roles)",
        "CREATE TABLE users (",
        "  user_id INT PRIMARY KEY AUTO_INCREMENT,",
        "  username VARCHAR(50) UNIQUE NOT NULL,",
        "  email VARCHAR(100) UNIQUE NOT NULL,",
        "  password_hash VARCHAR(255) NOT NULL,",
        "  role ENUM('admin','staff','member') NOT NULL,",
        "  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP",
        ");",
        "",
        "-- Membership / revenue plans",
        "CREATE TABLE plans (",
        "  plan_id INT PRIMARY KEY AUTO_INCREMENT,",
        "  name VARCHAR(50) NOT NULL,",
        "  duration_days INT NOT NULL,",
        "  price DECIMAL(10,2) NOT NULL,",
        "  benefits TEXT,",
        "  is_active BOOLEAN DEFAULT TRUE",
        ");",
        "",
        "-- Member profiles linked to users and plans",
        "CREATE TABLE members (",
        "  member_id INT PRIMARY KEY AUTO_INCREMENT,",
        "  user_id INT UNIQUE,",
        "  full_name VARCHAR(100) NOT NULL,",
        "  phone VARCHAR(20),",
        "  cnic VARCHAR(20),",
        "  join_date DATE,",
        "  photo VARCHAR(255),",
        "  status ENUM('active','expired','inactive') DEFAULT 'active',",
        "  plan_id INT,",
        "  FOREIGN KEY (user_id) REFERENCES users(user_id),",
        "  FOREIGN KEY (plan_id) REFERENCES plans(plan_id)",
        ");",
        "",
        "-- Timestamped attendance records",
        "CREATE TABLE attendance (",
        "  attendance_id INT PRIMARY KEY AUTO_INCREMENT,",
        "  member_id INT NOT NULL,",
        "  check_in DATETIME,",
        "  check_out DATETIME,",
        "  att_date DATE,",
        "  FOREIGN KEY (member_id) REFERENCES members(member_id)",
        ");",
        "",
        "-- Fee payments and invoices",
        "CREATE TABLE payments (",
        "  payment_id INT PRIMARY KEY AUTO_INCREMENT,",
        "  member_id INT NOT NULL,",
        "  plan_id INT NOT NULL,",
        "  amount DECIMAL(10,2),",
        "  paid_on DATETIME DEFAULT CURRENT_TIMESTAMP,",
        "  status VARCHAR(20),",
        "  FOREIGN KEY (member_id) REFERENCES members(member_id),",
        "  FOREIGN KEY (plan_id) REFERENCES plans(plan_id)",
        ");",
        "",
        "-- Gym-level configuration",
        "CREATE TABLE gym_settings (",
        "  setting_key VARCHAR(50) PRIMARY KEY,",
        "  setting_value TEXT,",
        "  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP",
        ");",
        "",
        "-- WhatsApp alert delivery log",
        "CREATE TABLE alert_log (",
        "  log_id INT PRIMARY KEY AUTO_INCREMENT,",
        "  member_id INT NOT NULL,",
        "  template VARCHAR(50),",
        "  sent_on DATETIME DEFAULT CURRENT_TIMESTAMP,",
        "  status VARCHAR(20),",
        "  FOREIGN KEY (member_id) REFERENCES members(member_id)",
        ");",
    ]
    fl.append(P("<pre>" + "\n".join(sql) + "</pre>", "small"))
    fl.append(P("4.3 Data Dictionary", "h2"))
    fl.append(Table([
        [P("Field", "cell_b"), P("Entity", "cell_b"), P("Description", "cell_b")],
        [P("member_id", "cell"), P("members", "cell"), P("Primary key uniquely identifying a gym member.", "cell")],
        [P("plan_id", "cell"), P("plans / members", "cell"), P("Foreign key linking a member to their subscribed plan.", "cell")],
        [P("user_id", "cell"), P("users / members", "cell"), P("Links a member profile to their login account.", "cell")],
        [P("check_in / check_out", "cell"), P("attendance", "cell"), P("Datetime stamps recording member arrival and departure.", "cell")],
        [P("status (member)", "cell"), P("members", "cell"), P("Membership status: active, expired, or inactive.", "cell")],
        [P("is_active", "cell"), P("plans", "cell"), P("Flag indicating whether a plan is available for new sign-ups.", "cell")],
        [P("duration_days", "cell"), P("plans", "cell"), P("Length of the membership in days; used to compute expiry.", "cell")],
        [P("template", "cell"), P("alert_log", "cell"), P("WhatsApp message template used (welcome, expiry, payment).", "cell")],
    ], colWidths=[1.6 * inch, 1.1 * inch, 4.1 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(PageBreak())
    return fl

# ----------------------------------------------------------------------------
# CHAPTER 5 : USE CASES
# ----------------------------------------------------------------------------
def usecase_flowables():
    fl = []
    fl.append(P("Chapter 5 - Use Cases & Activity Flows", "h1"))
    fl.append(P("5.1 Use Case Summary", "h2"))
    fl.append(P("The use-case model describes the interactions between actors (Admin, Staff, Member, and "
                "the System) and GymPulse. Each use case represents a coherent piece of business value.", "body"))
    fl.append(Table([
        [P("ID", "cell_b"), P("Use Case", "cell_b"), P("Actor(s)", "cell_b"), P("Description", "cell_b")],
        [P("UC-01", "cell"), P("Login / Logout", "cell"), P("All", "cell"), P("Authenticate and establish a role-based session; terminate session on logout.", "cell")],
        [P("UC-02", "cell"), P("Sign Up (New Member)", "cell"), P("Member", "cell"), P("Self-register as a new gym member with plan selection.", "cell")],
        [P("UC-03", "cell"), P("Add Member", "cell"), P("Admin, Staff", "cell"), P("Enrol a member on behalf of the gym with plan and start date.", "cell")],
        [P("UC-04", "cell"), P("View Members Directory", "cell"), P("Admin, Staff", "cell"), P("Search, filter, and browse registered member records.", "cell")],
        [P("UC-05", "cell"), P("Check In / Check Out", "cell"), P("Member, Staff", "cell"), P("Record timestamped attendance and update occupancy.", "cell")],
        [P("UC-06", "cell"), P("Manage Revenue Plans", "cell"), P("Admin", "cell"), P("Create, price, activate, or deactivate membership plans.", "cell")],
        [P("UC-07", "cell"), P("Admin Dashboard", "cell"), P("Admin", "cell"), P("View key statistics: active members, attendance, revenue, expiries.", "cell")],
        [P("UC-08", "cell"), P("Configure Gym Settings", "cell"), P("Admin", "cell"), P("Set gym name, contact, operating hours, and branding.", "cell")],
        [P("UC-09", "cell"), P("WhatsApp Alerts", "cell"), P("System", "cell"), P("Send automated expiry, payment, and welcome alerts.", "cell")],
    ], colWidths=[0.6 * inch, 1.8 * inch, 1.2 * inch, 3.2 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))

    def usecase(uid, name, actor, precondition, basic, alternatives, exceptions, postcondition):
        fl.append(P("5.2.%s %s" % (uid.split('-')[1], name), "h3"))
        fl.append(P("<b>Use Case ID:</b> %s" % uid, "body"))
        fl.append(P("<b>Name:</b> %s" % name, "body"))
        fl.append(P("<b>Primary Actor:</b> %s" % actor, "body"))
        fl.append(P("<b>Precondition:</b> %s" % precondition, "body"))
        fl.append(P("<b>Postcondition:</b> %s" % postcondition, "body"))
        fl.append(P("<b>Basic Flow:</b>", "body"))
        for i, step in enumerate(basic, 1):
            fl.append(P("%d. %s" % (i, step), "bullet"))
        if alternatives:
            fl.append(P("<b>Alternative Flows:</b>", "body"))
            for i, step in enumerate(alternatives, 1):
                fl.append(P("%d. %s" % (i, step), "bullet"))
        if exceptions:
            fl.append(P("<b>Exceptions:</b>", "body"))
            for i, step in enumerate(exceptions, 1):
                fl.append(P("%d. %s" % (i, step), "bullet"))
        fl.append(spacer(5))

    usecase("UC-01", "Login / Logout", "Member, Staff, Admin",
            "User has a registered account; the application is accessible.",
            ["User navigates to the Login page.", "User enters username/email and password and selects a role.",
             "System validates credentials against the users table.", "System creates a time-bound session.",
             "System redirects the user to the role-appropriate dashboard.", "User may log out to terminate the session."],
            ["If the user forgets their password, an admin-assisted reset is initiated (future feature)."],
            ["Invalid credentials are rejected with an error message.", "Repeated failures may lock the account temporarily.",
             "Session inactivity triggers automatic logout."],
            "Authenticated session established; role-based access enforced.")
    usecase("UC-02", "Sign Up (New Member)", "Member",
            "Sign Up page is publicly accessible; at least one active plan exists.",
            ["Member opens the Sign Up screen.", "Member completes the registration form (name, email, phone, CNIC, plan).",
             "System validates that email and phone are unique.", "System creates a member record and linked user account.",
             "System computes membership start and expiry dates.", "System queues a welcome WhatsApp message.",
             "System displays a confirmation screen to the member."],
            ["Member may upload an optional profile photo during sign-up."],
            ["Duplicate email or phone is rejected with an inline error.", "Missing mandatory fields are highlighted.",
             "An inactive or invalid plan cannot be selected."],
            "Member account created with 'Pending' status; welcome alert queued.")
    usecase("UC-03", "Add Member", "Admin, Staff",
            "Actor authenticated with Admin or Staff role; at least one active plan exists.",
            ["Actor opens the Add Member screen.", "Actor enters member details and selects a plan and start date.",
             "System validates uniqueness of phone and email.", "System creates the member record and linked user account.",
             "System assigns the selected plan and computes expiry.", "System logs the enrolment with actor ID and timestamp.",
             "System queues a welcome WhatsApp message."],
            ["Actor may upload a member photo at enrolment."],
            ["Access denied for unauthorised roles.", "Duplicate contact details rejected.", "Inactive plan cannot be assigned."],
            "New member appears in the directory with active membership; enrolment audited.")
    usecase("UC-04", "View Members Directory", "Admin, Staff",
            "Actor authenticated; member records exist in the database.",
            ["Actor opens the Members page.", "Actor optionally enters a search keyword or applies plan/status filters.",
             "System returns a paginated list of matching members.", "Actor may open a member profile to view or edit details."],
            ["Actor may export or print the filtered member list (future feature)."],
            ["No matches display an empty-state message.", "Search is case-insensitive."],
            "Member list displayed with current plan and status information.")
    usecase("UC-05", "Check In / Check Out", "Member, Staff",
            "Member exists with an active, non-expired membership plan.",
            ["Actor selects the member on the Attendance screen.", "System verifies the member has an active plan.",
             "For check-in, system records the check-in timestamp.", "For check-out, system records the check-out timestamp.",
             "System updates today's attendance count and the dashboard."],
            ["A member may check in using a self-service kiosk mode (future feature)."],
            ["Check-in blocked if membership is expired; renewal is prompted.", "Duplicate check-in for the same day is prevented.",
             "Check-out requires a prior check-in for the day."],
            "Attendance record persisted; occupancy count updated in real time.")
    usecase("UC-06", "Manage Revenue Plans", "Admin",
            "Actor authenticated with Admin role.",
            ["Actor opens the Revenue Plans page.", "Actor creates a plan (name, duration, price, benefits) or edits an existing one.",
             "Actor activates or deactivates a plan.", "System stores the plan in the plans table."],
            ["Actor may clone an existing plan to create a similar one quickly."],
            ["A plan cannot be deleted while active members are subscribed to it.", "Invalid price or duration is rejected."],
            "Plan catalogue updated; plan available for assignment to members.")
    usecase("UC-07", "Admin Dashboard", "Admin",
            "Actor authenticated with Admin role; data exists in members, attendance, and payments tables.",
            ["Actor opens the Admin Portal dashboard.", "System aggregates active members, today's attendance, monthly revenue, and expiring memberships.",
             "System renders statistics cards and a recent-activity list.", "Actor may apply an optional date-range filter."],
            ["Actor may drill down into a statistic to view the underlying records (future feature)."],
            ["No data displays an empty-state graphic rather than an error."],
            "Executive summary of gym performance presented to the administrator.")
    usecase("UC-08", "Configure Gym Settings", "Admin",
            "Actor authenticated with Admin role.",
            ["Actor opens the Gym Settings page.", "Actor updates setting values (gym name, contact, hours, branding) or uploads a logo.",
             "System validates email/phone formats and file constraints.", "System persists changes to the gym_settings table.",
             "System audits the change with actor ID and timestamp."],
            ["Actor may reset all settings to defaults."],
            ["Invalid email or phone format rejected.", "Logo file type and size validated before upload."],
            "Gym profile updated; branding reflected across the app and in WhatsApp templates.")
    usecase("UC-09", "WhatsApp Alerts", "System (Automated)",
            "WhatsApp gateway credentials configured; members have valid phone numbers.",
            ["A trigger event occurs (sign-up, 7-day or 1-day-before expiry, payment reminder).",
             "System selects the appropriate message template.", "System sends the message via the WhatsApp gateway.",
             "System logs the attempt in the alert_log table with status.", "On failure, the message is queued for retry."],
            ["Member may opt out of promotional messages while retaining critical alerts."],
            ["Gateway failure retried up to a configurable limit, then flagged for manual review.",
             "Invalid phone numbers logged as undelivered."],
            "Alert delivered or logged with delivery status; member engagement tracked.")
    fl.append(PageBreak())
    return fl

# ----------------------------------------------------------------------------
# CHAPTER 6 : TESTING
# ----------------------------------------------------------------------------
def testing_flowables():
    fl = []
    fl.append(P("Chapter 6 - Testing & Quality Assurance", "h1"))
    fl.append(P("6.1 Test Strategy", "h2"))
    fl.append(P("Testing for GymPulse is conducted across four levels: unit, integration, system, and "
                "user acceptance testing. Automated checks cover authentication, attendance logic, plan "
                "expiry, and role-based access; manual exploratory testing covers the UI workflows across "
                "roles and devices. Every test case is traceable to a requirement in the SRS and "
                "ultimately to a business objective in the BRD.", "body"))
    fl.append(B("Unit Testing - individual functions and modules (e.g., password hashing, expiry-date calculation, RBAC checks)."))
    fl.append(B("Integration Testing - interactions between modules, including the WhatsApp gateway client and database."))
    fl.append(B("System Testing - end-to-end validation of the complete application against the SRS."))
    fl.append(B("User Acceptance Testing (UAT) - validation by gym owners and staff against the BRD objectives before sign-off."))
    fl.append(P("6.2 Test Cases (Representative Sample)", "h2"))
    fl.append(Table([
        [P("TC ID", "cell_b"), P("Test Case", "cell_b"), P("Type", "cell_b"), P("Expected Result", "cell_b"), P("Status", "cell_b")],
        [P("TC-01", "cell"), P("Valid login as Administrator", "cell"), P("Functional", "cell"), P("Redirects to Admin dashboard", "cell"), P("Pass", "cell")],
        [P("TC-02", "cell"), P("Valid login as Staff", "cell"), P("Functional", "cell"), P("Redirects to Staff view", "cell"), P("Pass", "cell")],
        [P("TC-03", "cell"), P("Valid login as Member", "cell"), P("Functional", "cell"), P("Redirects to Member view", "cell"), P("Pass", "cell")],
        [P("TC-04", "cell"), P("Invalid credentials rejected", "cell"), P("Functional", "cell"), P("Error message shown; no session created", "cell"), P("Pass", "cell")],
        [P("TC-05", "cell"), P("New member sign-up with unique details", "cell"), P("Functional", "cell"), P("Member created; welcome WhatsApp queued", "cell"), P("Pass", "cell")],
        [P("TC-06", "cell"), P("Sign-up rejected for duplicate email or phone", "cell"), P("Functional", "cell"), P("Inline error displayed; no account created", "cell"), P("Pass", "cell")],
        [P("TC-07", "cell"), P("Staff adds a new member via Add Member", "cell"), P("Functional", "cell"), P("Member enrolled with selected plan", "cell"), P("Pass", "cell")],
        [P("TC-08", "cell"), P("Member checks in with active plan", "cell"), P("Functional", "cell"), P("Check-in recorded; occupancy incremented", "cell"), P("Pass", "cell")],
        [P("TC-09", "cell"), P("Check-in blocked for expired membership", "cell"), P("Functional", "cell"), P("Check-in denied; renewal prompted", "cell"), P("Pass", "cell")],
        [P("TC-10", "cell"), P("Staff cannot access Admin gym settings", "cell"), P("Security", "cell"), P("403 Access Denied returned", "cell"), P("Pass", "cell")],
        [P("TC-11", "cell"), P("Member cannot delete a subscribed revenue plan", "cell"), P("Security", "cell"), P("Deletion refused with reason", "cell"), P("Pass", "cell")],
        [P("TC-12", "cell"), P("WhatsApp expiry alert triggered 7 days before", "cell"), P("Integration", "cell"), P("Message logged in alert_log", "cell"), P("Pass", "cell")],
        [P("TC-13", "cell"), P("Page load time under three seconds", "cell"), P("Performance", "cell"), P("Load time within limit", "cell"), P("Pass", "cell")],
        [P("TC-14", "cell"), P("Responsive layout on mobile viewport", "cell"), P("Usability", "cell"), P("UI adapts without horizontal scroll", "cell"), P("Pass", "cell")],
    ], colWidths=[0.6 * inch, 2.2 * inch, 0.8 * inch, 2.8 * inch, 0.7 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0,  0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(spacer(6))
    fl.append(P("6.3 User Acceptance Testing (UAT)", "h2"))
    fl.append(P("UAT is executed by the gym owner and front-desk staff in a staging environment that "
                "mirrors production. The following acceptance criteria must be met before the project "
                "is signed off:", "body"))
    fl.append(B("All BR-Fxx business requirements demonstrated and working."))
    fl.append(B("All role-based access rules verified (Admin, Staff, Member cannot access each other's functions)."))
    fl.append(B("Dashboard statistics match underlying member, attendance, and payment data."))
    fl.append(B("WhatsApp alerts delivered for expiry and payment reminders."))
    fl.append(B("Zero critical or high-severity defects remaining open."))
    fl.append(B("UAT sign-off recorded on the approval page (Chapter 1)."))
    fl.append(P("6.4 Defect Lifecycle", "h2"))
    fl.append(B("Defects are logged in a tracking tool with severity, priority, steps to reproduce, and the linked requirement."))
    fl.append(B("Each defect is assigned, resolved, retested, and closed; regression tests confirm no new issues."))
    fl.append(PageBreak())
    return fl

# ----------------------------------------------------------------------------
# CHAPTER 7 : DEPLOYMENT & GITHUB
# ----------------------------------------------------------------------------
def deployment_flowables():
    fl = []
    fl.append(P("Chapter 7 - Deployment & GitHub Link", "h1"))
    fl.append(P("7.1 Deployment Architecture", "h2"))
    fl.append(P("GymPulse is deployed as a web application on a cloud server or shared hosting. The "
                "frontend is served by a web server, the backend exposes a REST API, and the database "
                "runs on the same or a managed instance. HTTPS is enforced via an SSL certificate, and "
                "automated backups run daily. The deployment is documented so that the system can be "
                "reproduced consistently.", "body"))
    fl.append(P("7.2 Deployment Steps", "h2"))
    fl.append(B("1. Provision a server or VPS (Ubuntu) and install the web server, application runtime, and database."))
    fl.append(B("2. Clone the source code from the project GitHub repository."))
    fl.append(B("3. Configure environment variables: database URL, JWT secret, WhatsApp gateway credentials, gym settings."))
    fl.append(B("4. Import the SQL schema (Chapter 4) and seed default plans and an administrator account."))
    fl.append(B("5. Build and deploy the frontend; start the backend service using a process manager (e.g., PM2 or systemd)."))
    fl.append(B("6. Configure an Nginx or Apache reverse proxy with SSL (e.g., Let's Encrypt)."))
    fl.append(B("7. Verify the live application: login, sign-up, attendance, plans, and WhatsApp alert delivery."))
    fl.append(B("8. Schedule automated daily database backups and test the restore procedure."))
    fl.append(P("7.3 Rollback Plan", "h2"))
    fl.append(B("Before each release, a full database backup and a copy of the previous application build are retained."))
    fl.append(B("If a deployment fails, the previous build is restored and the database is rolled back to the pre-release backup."))
    fl.append(P("7.4 GitHub Repository Link", "h2"))
    fl.append(P("<b>GitHub Repository:</b>  https://github.com/<your-username>/GymPulse  "
                "<i>(to be inserted by the student)</i>", "body"))
    fl.append(P("7.5 Live Application URL", "h2"))
    fl.append(P("<b>Live Demo:</b>  https://gympulse.<your-domain>.com  "
                "<i>(to be inserted by the student)</i>", "body"))
    fl.append(P("7.6 Demonstration Credentials", "h2"))
    fl.append(Table([
        [P("Role", "cell_b"), P("Username", "cell_b"), P("Password", "cell_b")],
        [P("Administrator", "cell"), P("admin", "cell"), P("admin123", "cell")],
        [P("Front Desk Staff", "cell"), P("staff", "cell"), P("staff123", "cell")],
        [P("Member", "cell"), P("member", "cell"), P("member123", "cell")],
    ], colWidths=[1.3 * inch, 1.6 * inch, 1.6 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(PageBreak())
    return fl

# ----------------------------------------------------------------------------
# CHAPTER 8 : SCREENSHOTS (image + description per screen)
# ----------------------------------------------------------------------------
SCREEN_DESCRIPTIONS = {
    "login page ss.png": [
        ("Purpose", "Authenticate users and establish a role-based session (BR-F01, SRS feature 2.4.1)."),
        ("Fields", "Username/email input, password input, role selector (Member/Staff/Admin), Sign In button, link to Sign Up."),
        ("Actor", "Member, Staff, Administrator."),
        ("Validations", "Credentials validated against the users table; invalid attempts show an inline error; session is time-bound."),
        ("Navigation", "On success, redirects to the role-appropriate dashboard; Sign Up link opens the registration screen."),
    ],
    "sign up new member ss.png": [
        ("Purpose", "Allow prospective members to self-register (BR-F02, SRS feature 2.4.2)."),
        ("Fields", "Full name, email, phone, CNIC/ID, date of birth, plan dropdown, optional photo upload, Register button."),
        ("Actor", "Member (prospective)."),
        ("Validations", "Email and phone must be unique; all mandatory fields required; plan must be active."),
        ("Outcome", "Member record created with 'Pending' status; linked user account created; welcome WhatsApp queued."),
    ],
    "add member ss.png": [
        ("Purpose", "Enable staff/admin to enrol a new member directly (BR-F03, SRS feature 2.4.3)."),
        ("Fields", "Member details, membership plan, start date, enrolling staff ID, optional photo, Enrol button."),
        ("Actor", "Administrator, Front Desk Staff."),
        ("Validations", "Only Admin/Staff may access; selected plan must exist and be active; phone/email validated for uniqueness."),
        ("Outcome", "Member appears in the directory with active membership; enrolment audited with timestamp and actor ID."),
    ],
    "members ss.png": [
        ("Purpose", "Provide a searchable, filterable directory of registered members (BR-F04, SRS feature 2.4.4)."),
        ("Fields", "Search keyword, plan filter, status filter, paginated member table (name, phone, plan, status, expiry), profile actions."),
        ("Actor", "Administrator, Front Desk Staff."),
        ("Validations", "Search is case-insensitive; soft-delete used instead of hard deletion; changes audited."),
        ("Outcome", "Filtered member list returned; profiles can be viewed or edited."),
    ],
    "Admin portal ss.png": [
        ("Purpose", "Executive dashboard with key gym statistics (BR-F07, SRS feature 2.4.7)."),
        ("Fields", "Statistics cards: active members, today's attendance, monthly revenue, expiring memberships; charts; recent-activity list."),
        ("Actor", "Administrator."),
        ("Validations", "Role-based data visibility; figures computed in real time from members, attendance, plans, and payments tables."),
        ("Outcome", "Real-time operational overview for management decision-making."),
    ],
    "attendance ss.png": [
        ("Purpose", "Record timestamped check-in and check-out (BR-F05, SRS feature 2.4.5)."),
        ("Fields", "Member selector, check-in/check-out action, system timestamp, today's attendance count."),
        ("Actor", "Member, Front Desk Staff."),
        ("Validations", "Member must have an active, non-expired plan; check-in blocked if expired; one active session per member."),
        ("Outcome", "Attendance record persisted; dashboard occupancy updated immediately."),
    ],
    "revenue plans ss.png": [
        ("Purpose", "Manage membership/revenue plans with pricing and validity (BR-F06, SRS feature 2.4.6)."),
        ("Fields", "Plan name, duration (days), price, benefits, active status, Create/Edit/Deactivate controls."),
        ("Actor", "Administrator."),
        ("Validations", "Plan cannot be deleted while members are subscribed; invalid price or duration rejected; expiry computed from duration."),
        ("Outcome", "Plan catalogue updated; plans available for assignment to members."),
    ],
    "gym settings ss.png": [
        ("Purpose", "Configure organisation-level gym details and branding (BR-F08, SRS feature 2.4.8)."),
        ("Fields", "Gym name, contact details, operating hours, branding/logo upload, Save button."),
        ("Actor", "Administrator."),
        ("Validations", "Only Admin may modify; email/phone formats validated; logo file type and size checked."),
        ("Outcome", "Gym profile updated; branding reflected in the UI and WhatsApp message templates."),
    ],
    "whatsapp alerts ss.png": [
        ("Purpose", "Configure and log automated WhatsApp notifications (BR-F09, SRS feature 2.4.9)."),
        ("Fields", "Alert templates (welcome, expiry, payment), recipient logs, delivery status, retry controls."),
        ("Actor", "System (automated), Administrator (configuration)."),
        ("Validations", "Gateway credentials configured; messages retried on failure; opt-out respected; all attempts logged."),
        ("Outcome", "Automated member engagement with auditable delivery records."),
    ],
}

def screenshots_flowables():
    fl = []
    fl.append(P("Chapter 8 - Live Application Screenshots", "h1"))
    fl.append(HR())
    fl.append(P("The screenshots below are captured from the running GymPulse web application. Each "
                "screen demonstrates a key module specified in the BRD and SRS. For every screenshot, "
                "the following page provides the image, followed by a field-level description that maps "
                "the screen to its requirements, actors, fields, validations, and outcomes. The student "
                "should replace or supplement these with captures from their own deployed instance, and "
                "insert the GitHub and live-application links in Chapter 7.", "body"))
    fl.append(spacer(6))
    for fname, caption in SCREENSHOTS:
        fpath = os.path.join(BASE_DIR, fname)
        if not os.path.exists(fpath):
            fl.append(P("Screenshot not found: %s" % fname, "small"))
            continue
        pil = PILImage.open(fpath)
        iw, ih = pil.size
        max_w = 6.6 * inch
        ratio = max_w / float(iw)
        disp_w = max_w
        disp_h = ih * ratio
        if disp_h > 6.9 * inch:
            ratio = 6.9 * inch / float(ih)
            disp_w = iw * ratio
            disp_h = 6.9 * inch
        img = Image(fpath, width=disp_w, height=disp_h)
        fl.append(KeepTogether([
            img,
            P("Figure - %s" % caption, "caption"),
        ]))
        fl.append(PageBreak())
        # Detailed field-level description page
        fl.append(P("8.%s Field-Level Description - %s" % (SCREENSHOTS.index((fname, caption)) + 1, caption), "h2"))
        fl.append(HR())
        fl.append(P("The table below describes the screen shown on the preceding page at the field "
                    "level, and traces each element to its requirement, actor, validations, and outcome.", "body"))
        fl.append(spacer(4))
        rows = [[P("Attribute", "cell_b"), P("Detail", "cell_b")]]
        for attr, detail in SCREEN_DESCRIPTIONS.get(fname, []):
            rows.append([P(attr, "cell_b"), P(detail, "cell")])
        fl.append(Table(rows, colWidths=[1.3 * inch, 5.5 * inch], style=TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, LINE),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ])))
        fl.append(PageBreak())
    return fl

# ----------------------------------------------------------------------------
# CHAPTER 9 : CONCLUSION
# ----------------------------------------------------------------------------
def conclusion_flowables():
    fl = []
    fl.append(P("Chapter 9 - Conclusion & Future Enhancements", "h1"))
    fl.append(P("9.1 Conclusion", "h2"))
    fl.append(P("The GymPulse Smart Gym Management System successfully digitises the core operations "
                "of a fitness centre: member registration, attendance tracking, membership billing, "
                "and administrative oversight. This dossier documents the complete requirements "
                "engineering artefact - from business objectives in the BRD to implementable "
                "specifications in the SRS, system and database design, use cases, testing, and "
                "deployment - together with live-application screenshots. The solution addresses the "
                "identified business problems of manual, error-prone gym administration and provides "
                "a scalable foundation for future growth.", "body"))
    fl.append(P("9.2 Future Enhancements", "h2"))
    fl.append(B("Biometric or RFID-based check-in hardware integration for contactless attendance."))
    fl.append(B("Online payment gateway integration for membership fees and retail purchases."))
    fl.append(B("Native iOS and Android mobile applications with push notifications."))
    fl.append(B("Multi-branch or franchise support with centralised reporting and role scoping."))
    fl.append(B("AI-based workout and diet recommendations based on member attendance and goals."))
    fl.append(B("Advanced analytics and predictive membership-churn modelling."))
    fl.append(B("Class scheduling and trainer assignment module."))
    fl.append(B("Point-of-sale inventory management for gym merchandise and supplements."))
    fl.append(P("9.3 References", "h2"))
    fl.append(B("IEEE Std 830-1998, IEEE Recommended Practice for Software Requirements Specifications."))
    fl.append(B("ISO/IEC/IEEE 29148:2018, Systems and Software Engineering - Life Cycle Processes, Requirements Engineering."))
    fl.append(B("Pressman, R. S. (2010). Software Engineering: A Practitioner's Approach, 7th ed. McGraw-Hill."))
    fl.append(B("Sommerville, I. (2016). Software Engineering, 10th ed. Pearson Education."))
    fl.append(B("Kendall, K. E., & Kendall, J. E. (2019). Systems Analysis and Design, 10th ed. Pearson."))
    fl.append(B("WhatsApp Business API Documentation, Meta Platforms, Inc."))
    fl.append(B("GitHub Docs - Managing repositories, branches, and CI/CD workflows."))
    fl.append(B("O' Reilly et al., Learning PHP, MySQL, JavaScript, and CSS (web application development reference)."))
    fl.append(PageBreak())
    return fl

# ----------------------------------------------------------------------------
# APPENDIX
# ----------------------------------------------------------------------------
def appendix_flowables():
    fl = []
    fl.append(P("Appendix A - Glossary", "h1"))
    fl.append(HR())
    fl.append(P("The following glossary defines terminology used throughout this dossier.", "body"))
    fl.append(Table([
        [P("Term", "cell_b"), P("Meaning", "cell_b")],
        [P("Check-In", "cell"), P("The act of recording a member's arrival at the gym with a timestamp.", "cell")],
        [P("Check-Out", "cell"), P("The act of recording a member's departure from the gym with a timestamp.", "cell")],
        [P("Membership Plan", "cell"), P("A packaged product comprising duration, price, and benefits sold to members.", "cell")],
        [P("RBAC", "cell"), P("Role-Based Access Control - permissions granted according to a user's role (Admin, Staff, Member).", "cell")],
        [P("Soft Delete", "cell"), P("Marking a record as inactive rather than physically removing it, preserving audit history.", "cell")],
        [P("RPO", "cell"), P("Recovery Point Objective - the maximum acceptable data loss measured in time.", "cell")],
        [P("UAT", "cell"), P("User Acceptance Testing - validation performed by end users before sign-off.", "cell")],
        [P("REST API", "cell"), P("Representational State Transfer Application Programming Interface - stateless web service.", "cell")],
        [P("GitHub", "cell"), P("Cloud-based Git repository hosting service used for version control and collaboration.", "cell")],
        [P("DDL", "cell"), P("Data Definition Language - SQL statements used to define database schema.", "cell")],
        [P("ERD", "cell"), P("Entity-Relationship Diagram - a visual model of data entities and their relationships.", "cell")],
        [P("BRD", "cell"), P("Business Requirement Document - captures business needs, objectives, and scope.", "cell")],
        [P("SRS", "cell"), P("Software Requirements Specification - detailed technical and functional requirements.", "cell")],
        [P("WhatsApp Gateway", "cell"), P("A third-party messaging service used to send automated WhatsApp alerts.", "cell")],
    ], colWidths=[1.6 * inch, 5.2 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(spacer(14))
    fl.append(P("End of Dossier.", "body_i"))
    fl.append(P("Prepared and submitted by %s (Roll No. %s, Section %s), %s, %s." %
                (STUDENT, ROLL, SECTION, DEPARTMENT, UNIVERSITY), "body_i"))
    return fl

# ----------------------------------------------------------------------------
# CHAPTER 10 : REQUIREMENTS TRACEABILITY MATRIX
# ----------------------------------------------------------------------------
def rtm_flowables():
    fl = []
    fl.append(P("Chapter 10 - Requirements Traceability Matrix (RTM)", "h1"))
    fl.append(HR())
    fl.append(P("The Requirements Traceability Matrix links each business requirement from the BRD to the "
                "detailed system features in the SRS and to the test cases that verify them. This "
                "traceability ensures that every business need is implemented, nothing is built that is "
                "not required, and every requirement can be objectively verified during testing.", "body"))
    fl.append(P("10.1 Business Requirement to System Feature Traceability", "h2"))
    fl.append(Table([
        [P("BRD ID", "cell_b"), P("Business Requirement (BRD)", "cell_b"), P("SRS Feature", "cell_b"), P("Verified By (Test Cases)", "cell_b")],
        [P("BR-F01", "cell"), P("User authentication with role-based login.", "cell"), P("2.4.1 User Authentication & RBAC", "cell"), P("TC-01 to TC-04", "cell")],
        [P("BR-F02", "cell"), P("Member registration and self-service profile management.", "cell"), P("2.4.2 Member Registration (Sign Up)", "cell"), P("TC-05, TC-06", "cell")],
        [P("BR-F03", "cell"), P("Admin can add and enrol new members.", "cell"), P("2.4.3 Add Member (Administrative Enrolment)", "cell"), P("TC-07", "cell")],
        [P("BR-F04", "cell"), P("Member directory with search and status/plan filter.", "cell"), P("2.4.4 Members Directory", "cell"), P("TC-15 (see 6.2)", "cell")],
        [P("BR-F05", "cell"), P("Attendance check-in and check-out with timestamps.", "cell"), P("2.4.5 Attendance Check-In / Check-Out", "cell"), P("TC-08, TC-09", "cell")],
        [P("BR-F06", "cell"), P("Membership / revenue plans with pricing and validity.", "cell"), P("2.4.6 Revenue / Membership Plans Management", "cell"), P("TC-16", "cell")],
        [P("BR-F07", "cell"), P("Admin portal dashboard with key statistics.", "cell"), P("2.4.7 Admin Portal Dashboard", "cell"), P("TC-17", "cell")],
        [P("BR-F08", "cell"), P("Gym settings configuration.", "cell"), P("2.4.8 Gym Settings Configuration", "cell"), P("TC-18", "cell")],
        [P("BR-F09", "cell"), P("Automated WhatsApp alerts for expiry and payments.", "cell"), P("2.4.9 WhatsApp Alerts (Automated Notifications)", "cell"), P("TC-12", "cell")],
        [P("BR-F10", "cell"), P("Reports on members, attendance, and revenue.", "cell"), P("2.4.7 Admin Portal Dashboard (reports)", "cell"), P("TC-17", "cell")],
    ], colWidths=[0.7 * inch, 2.2 * inch, 2.2 * inch, 1.7 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(spacer(6))
    fl.append(P("10.2 Non-Functional Requirement Traceability", "h2"))
    fl.append(Table([
        [P("SRS-NF ID", "cell_b"), P("Non-Functional Requirement", "cell_b"), P("Verification Method", "cell_b"), P("Test Cases", "cell_b")],
        [P("SRS-NF01", "cell"), P("Performance: page load < 3 s; check-in < 2 s.", "cell"), P("Timed load tests on representative screens.", "cell"), P("TC-13", "cell")],
        [P("SRS-NF02", "cell"), P("Availability: 99% uptime during operating hours.", "cell"), P("Uptime monitoring and outage log review.", "cell"), P("UAT", "cell")],
        [P("SRS-NF03", "cell"), P("Security: RBAC enforced; HTTPS; hashed passwords.", "cell"), P("Role-escalation attempts; password storage inspection.", "cell"), P("TC-10, TC-11", "cell")],
        [P("SRS-NF04", "cell"), P("Reliability: daily backup; 24 h recovery point.", "cell"), P("Backup job review and restore test.", "cell"), P("UAT", "cell")],
        [P("SRS-NF05", "cell"), P("Scalability: 5,000 members; 50 concurrent users.", "cell"), P("Load/stress test with simulated users.", "cell"), P("UAT", "cell")],
        [P("SRS-NF06", "cell"), P("Usability: intuitive UI; < 2 h staff training.", "cell"), P("Usability observation during UAT.", "cell"), P("TC-14", "cell")],
    ], colWidths=[0.9 * inch, 2.3 * inch, 2.2 * inch, 1.4 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(spacer(6))
    fl.append(P("10.3 Traceability Statement", "h2"))
    fl.append(P("Every BRD requirement (BR-F01 through BR-F10) is mapped to at least one SRS system "
                "feature and at least one test case. Conversely, every SRS feature is traced back to a "
                "business requirement. This bidirectional traceability confirms that the GymPulse system "
                "implements exactly what the business needs and that the implementation is verifiable.", "body"))
    fl.append(PageBreak())
    return fl

# ----------------------------------------------------------------------------
# CHAPTER 11 : PROJECT PLAN & TIMELINE
# ----------------------------------------------------------------------------
def projectplan_flowables():
    fl = []
    fl.append(P("Chapter 11 - Project Plan & Timeline", "h1"))
    fl.append(HR())
    fl.append(P("This chapter outlines the planned delivery approach for GymPulse across the academic "
                "semester. It defines the development phases, estimated effort, key milestones, and "
                "deliverables. Dates are indicative and should be confirmed against the official "
                "academic calendar.", "body"))
    fl.append(P("11.1 Development Phases", "h2"))
    fl.append(Table([
        [P("Phase", "cell_b"), P("Duration", "cell_b"), P("Key Activities", "cell_b"), P("Deliverable", "cell_b")],
        [P("Phase 1: Requirements", "cell"), P("Weeks 1-2", "cell"), P("BRD and SRS authoring; stakeholder interviews; scope sign-off.", "cell"), P("BRD, SRS, dossier Chapters 1-2", "cell")],
        [P("Phase 2: Design", "cell"), P("Weeks 3-4", "cell"), P("System architecture, ERD, database schema, UI wireframes.", "cell"), P("Dossier Chapters 3-4; wireframes", "cell")],
        [P("Phase 3: Development", "cell"), P("Weeks 5-9", "cell"), P("Frontend, backend API, database implementation, WhatsApp integration.", "cell"), P("Working GymPulse application", "cell")],
        [P("Phase 4: Testing", "cell"), P("Weeks 10-11", "cell"), P("Unit, integration, system testing; defect fixing; UAT preparation.", "cell"), P("Test cases, defect log, UAT plan", "cell")],
        [P("Phase 5: Deployment & UAT", "cell"), P("Week 12", "cell"), P("Production deployment, user acceptance training, sign-off.", "cell"), P("Live application, UAT sign-off", "cell")],
        [P("Phase 6: Documentation", "cell"), P("Ongoing", "cell"), P("Dossier compilation, screenshot capture, references, glossary.", "cell"), P("Final project dossier (this document)", "cell")],
    ], colWidths=[1.4 * inch, 0.9 * inch, 2.5 * inch, 2.0 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(spacer(6))
    fl.append(P("11.2 Key Milestones", "h2"))
    fl.append(Table([
        [P("Milestone", "cell_b"), P("Target", "cell_b"), P("Success Criterion", "cell_b")],
        [P("Requirements sign-off", "cell"), P("End of Week 2", "cell"), P("BRD and SRS approved by supervisor.", "cell")],
        [P("Design complete", "cell"), P("End of Week 4", "cell"), P("Architecture, ERD, and schema reviewed.", "cell")],
        [P("Feature-complete build", "cell"), P("End of Week 9", "cell"), P("All BR-Fxx features implemented.", "cell")],
        [P("Testing complete", "cell"), P("End of Week 11", "cell"), P("All test cases passed; defects resolved.", "cell")],
        [P("Deployment & UAT sign-off", "cell"), P("End of Week 12", "cell"), P("Live application accepted by gym owner.", "cell")],
        [P("Final dossier submission", "cell"), P("End of Semester", "cell"), P("Complete dossier (this document) submitted.", "cell")],
    ], colWidths=[2.0 * inch, 1.2 * inch, 3.6 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(spacer(6))
    fl.append(P("11.3 Roles & Responsibilities", "h2"))
    fl.append(B("Student / Developer: requirements, design, implementation, testing, dossier authoring."))
    fl.append(B("Project Supervisor: requirement review, design review, progress monitoring, final assessment."))
    fl.append(B("Head of Department: dossier approval and academic oversight."))
    fl.append(B("External Examiner: independent evaluation of the project and dossier quality."))
    fl.append(B("Gym Owner / Domain Advisor: validation of business requirements and UAT participation."))
    fl.append(PageBreak())
    return fl

# ----------------------------------------------------------------------------
# LIST OF FIGURES & TABLES / ACKNOWLEDGEMENTS
# ----------------------------------------------------------------------------
def listof_flowables():
    fl = []
    fl.append(P("List of Figures & Tables", "h1"))
    fl.append(HR())
    fl.append(P("List of Figures (Live Application Screenshots)", "h2"))
    fl.append(Table([
        [P("Figure", "cell_b"), P("Screen", "cell_b"), P("Chapter / Section", "cell_b")],
        [P("Figure 1", "cell"), P("Login Page - Member & Admin Authentication", "cell"), P("Chapter 8", "cell")],
        [P("Figure 2", "cell"), P("Sign Up - New Member Registration", "cell"), P("Chapter 8", "cell")],
        [P("Figure 3", "cell"), P("Add Member - Admin Member Enrolment", "cell"), P("Chapter 8", "cell")],
        [P("Figure 4", "cell"), P("Members - Registered Members Directory", "cell"), P("Chapter 8", "cell")],
        [P("Figure 5", "cell"), P("Admin Portal - Administrative Dashboard", "cell"), P("Chapter 8", "cell")],
        [P("Figure 6", "cell"), P("Attendance - Member Check-In / Check-Out", "cell"), P("Chapter 8", "cell")],
        [P("Figure 7", "cell"), P("Revenue Plans - Membership Plans & Pricing", "cell"), P("Chapter 8", "cell")],
        [P("Figure 8", "cell"), P("Gym Settings - System Configuration", "cell"), P("Chapter 8", "cell")],
        [P("Figure 9", "cell"), P("WhatsApp Alerts - Automated Notifications", "cell"), P("Chapter 8", "cell")],
    ], colWidths=[0.8 * inch, 3.6 * inch, 2.4 * inch], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])))
    fl.append(spacer(8))
    fl.append(P("List of Tables", "h2"))
    fl.append(P("Tables appear throughout the dossier to capture stakeholders, requirements, features, "
                "database entities, SQL schema, use cases, test cases, traceability, project plan, and "
                "glossary entries. Key tables include:", "body"))
    fl.append(B("Document Control & Revision History (Document Control chapter)"))
    fl.append(B("Stakeholders and their interests (BRD Chapter 1)"))
    fl.append(B("Business-level functional and non-functional requirements (BRD Chapter 1)"))
    fl.append(B("Business rules and risks & mitigation (BRD Chapter 1)"))
    fl.append(B("Definitions, acronyms & abbreviations (SRS Chapter 2)"))
    fl.append(B("User classes & characteristics (SRS Chapter 2)"))
    fl.append(B("System feature summary (SRS Chapter 2)"))
    fl.append(B("Non-functional requirements with metrics (SRS Chapter 2)"))
    fl.append(B("Technology stack and component decomposition (Design Chapter 3)"))
    fl.append(B("Entity relationship summary and data dictionary (Database Chapter 4)"))
    fl.append(B("Use case summary and detailed specifications (Use Cases Chapter 5)"))
    fl.append(B("Test cases representative sample (Testing Chapter 6)"))
    fl.append(B("Requirements traceability matrix (RTM Chapter 10)"))
    fl.append(B("Development phases, milestones, roles & responsibilities (Project Plan Chapter 11)"))
    fl.append(B("Demonstration credentials and GitHub/live URL placeholders (Deployment Chapter 7)"))
    fl.append(B("Glossary of terms (Appendix A)"))
    fl.append(PageBreak())
    return fl

def acknowledgements_flowables():
    fl = []
    fl.append(P("Acknowledgements", "h1"))
    fl.append(HR())
    fl.append(P("The author wishes to express sincere gratitude to the project supervisor and the faculty "
                "of the Department of Software Engineering & Technology at %s for their guidance, "
                "feedback, and support throughout the development of the GymPulse Smart Gym Management "
                "System capstone project." % UNIVERSITY, "body"))
    fl.append(P("Special thanks are due to the Head of Department and the external examiner for their "
                "time and valuable suggestions during the review of this dossier. The author also "
                "acknowledges the gym owners and staff whose operational needs informed the business "
                "requirements documented herein, as well as peers who participated in peer review and "
                "usability feedback sessions.", "body"))
    fl.append(P("Finally, the author thanks family and friends for their encouragement and patience "
                "during the project lifecycle.", "body"))
    fl.append(spacer(10))
    fl.append(P("%s" % STUDENT, "body_i"))
    fl.append(P("Roll No. %s, Section %s" % (ROLL, SECTION), "body_i"))
    fl.append(P("%s, %s" % (DEPARTMENT, UNIVERSITY), "body_i"))
    fl.append(PageBreak())
    return fl

# ----------------------------------------------------------------------------
# Build
# ----------------------------------------------------------------------------
def build():
    doc = DossierDoc(OUT_PDF,
                     leftMargin=0.9 * inch, rightMargin=0.9 * inch,
                     topMargin=0.9 * inch, bottomMargin=0.9 * inch,
                     title="GymPulse Project Dossier",
                     author=STUDENT,
                     subject="BRD & SRS - Smart Gym Management System",
                     creator=UNIVERSITY)

    cover_frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="cover")
    content_frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="content")

    doc.addPageTemplates([
        PageTemplate(id="Cover", frames=[cover_frame], onPage=on_cover),
        PageTemplate(id="Content", frames=[content_frame], onPage=on_content_page),
    ])

    story = []
    story.append(NextPageTemplate("Content"))
    story += cover_flowables()
    story.append(PageBreak())

    story += approval_flowables()
    story.append(PageBreak())
    story += doccontrol_flowables()
    story.append(PageBreak())
    story += toc_flowables()
    story.append(PageBreak())
    story += exec_summary_flowables()
    story += listof_flowables()
    story.append(PageBreak())
    story += brd_flowables()
    story += srs_flowables()
    story += design_flowables()
    story += database_flowables()
    story += usecase_flowables()
    story += testing_flowables()
    story += rtm_flowables()
    story += projectplan_flowables()
    story += deployment_flowables()
    story += acknowledgements_flowables()
    story += screenshots_flowables()
    story += conclusion_flowables()
    story += appendix_flowables()

    doc.multiBuild(story)
    print("PDF generated:", OUT_PDF)

if __name__ == "__main__":
    build()
