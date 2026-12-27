import io

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from app.schemas.api import AnalyticsOut, StudentOut


def _document(story_builder) -> bytes:
    buffer = io.BytesIO()
    document = SimpleDocTemplate(buffer, pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm, topMargin=16 * mm, bottomMargin=16 * mm)
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle("TitleInk", parent=styles["Title"], textColor=colors.HexColor("#1b1914"), fontSize=18, leading=22)
    body = ParagraphStyle("BodyInk", parent=styles["Normal"], textColor=colors.HexColor("#3d3830"), fontSize=10, leading=14)
    document.build(story_builder(title_style, body))
    return buffer.getvalue()


def _table(data: list[list[str]]) -> Table:
    table = Table(data, repeatRows=1)
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#172033")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#f3efe6")),
                ("FONTNAME", (0, 0), (-1, 0), "Times-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#fffcf7")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#fffcf7"), colors.HexColor("#f6f1e8")]),
                ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#e3dccf")),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    return table


def students_pdf(students: list[StudentOut], passing_grade: float) -> bytes:
    def story(title_style, body):
        passed = sum(1 for student in students if student.passed)
        return [
            Paragraph("Student record report", title_style),
            Spacer(1, 8),
            Paragraph(
                f"{len(students)} students. {passed} at or above the pass mark of {passing_grade:g}.",
                body,
            ),
            Spacer(1, 12),
            _table(
                [["ID", "Name", "Age", "Grade", "Status"]]
                + [
                    [
                        str(student.id),
                        student.name,
                        str(student.age),
                        f"{student.grade:.2f}",
                        "Passed" if student.passed else "Failed",
                    ]
                    for student in students
                ]
            ),
        ]

    return _document(story)


def profile_pdf(student: StudentOut, passing_grade: float) -> bytes:
    def story(title_style, body):
        status = "Passed" if student.passed else "Failed"
        return [
            Paragraph("Student profile", title_style),
            Spacer(1, 8),
            Paragraph(f"<b>{student.name}</b>", body),
            Spacer(1, 6),
            Paragraph(f"Student ID: {student.id}", body),
            Paragraph(f"Age: {student.age}", body),
            Paragraph(f"Grade: {student.grade:.2f}", body),
            Paragraph(f"Status: {status} (pass mark {passing_grade:g})", body),
            Spacer(1, 8),
            Paragraph(
                f"Registered {student.created_at:%d %b %Y}. Last updated {student.updated_at:%d %b %Y}.",
                body,
            ),
        ]

    return _document(story)


def analytics_pdf(report: AnalyticsOut) -> bytes:
    def story(title_style, body):
        lines = [
            Paragraph("Academic statistics", title_style),
            Spacer(1, 8),
            Paragraph(f"Students: {report.total}", body),
            Paragraph(f"Passed: {report.passed} ({report.pass_rate:.2f}%)", body),
            Paragraph(f"Failed: {report.failed} ({report.fail_rate:.2f}%)", body),
            Paragraph(f"Average grade: {report.average_grade:.2f}", body),
            Paragraph(f"Pass mark: {report.passing_grade:g}", body),
            Spacer(1, 8),
        ]
        for insight in report.insights:
            lines.append(Paragraph(insight, body))
        lines.append(Spacer(1, 12))
        lines.append(
            _table([["Range", "Students"]] + [[bucket.label, str(bucket.count)] for bucket in report.distribution])
        )
        return lines

    return _document(story)
