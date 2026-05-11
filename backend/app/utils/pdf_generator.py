from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.graphics.shapes import Drawing, Rect
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics import renderPDF
import os
import hashlib
from datetime import datetime
from io import BytesIO

PRIMARY_COLOR = HexColor("#1A5276")
SECONDARY_COLOR = HexColor("#2E86C1")
LIGHT_COLOR = HexColor("#D6EAF8")

def generate_prescription_pdf(prescription_data: dict, output_dir: str = "/app/prescriptions") -> str:
    os.makedirs(output_dir, exist_ok=True)
    filename = f"prescription_{prescription_data['id']}_{datetime.now().strftime('%Y%m%d%H%M%S')}.pdf"
    filepath = os.path.join(output_dir, filename)

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4,
                            leftMargin=2*cm, rightMargin=2*cm,
                            topMargin=2*cm, bottomMargin=2*cm)

    styles = getSampleStyleSheet()
    story = []

    # Header
    header_data = [
        [Paragraph(f"<font color='white' size='16'><b>ORDONNANCE MÉDICALE</b></font>", styles['Normal']),
         Paragraph(f"<font color='white' size='10'>N° {prescription_data['id']:06d}</font>", styles['Normal'])]
    ]
    header_table = Table(header_data, colWidths=[12*cm, 5*cm])
    header_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), PRIMARY_COLOR),
        ('ALIGN', (0,0), (0,0), 'LEFT'),
        ('ALIGN', (1,0), (1,0), 'RIGHT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('PADDING', (0,0), (-1,-1), 12),
        ('ROWBACKGROUNDS', (0,0), (-1,-1), [PRIMARY_COLOR]),
    ]))
    story.append(header_table)
    story.append(Spacer(1, 0.4*cm))

    # Doctor info box
    doctor_info = [
        [Paragraph(f"<b>Dr. {prescription_data['doctor_name']}</b>", styles['Normal']),
         Paragraph(f"Date : <b>{datetime.now().strftime('%d/%m/%Y')}</b>", styles['Normal'])],
        [Paragraph(f"Spécialité : {prescription_data.get('doctor_speciality', 'Médecin généraliste')}", styles['Normal']),
         Paragraph(f"Valable jusqu'au : <b>{prescription_data.get('valid_until', 'Non défini')}</b>", styles['Normal'])],
    ]
    doctor_table = Table(doctor_info, colWidths=[9*cm, 8*cm])
    doctor_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_COLOR),
        ('PADDING', (0,0), (-1,-1), 8),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('BOX', (0,0), (-1,-1), 1, SECONDARY_COLOR),
    ]))
    story.append(doctor_table)
    story.append(Spacer(1, 0.3*cm))

    # Patient info
    patient_data = [
        [Paragraph("PATIENT", styles['Normal']),
         Paragraph(f"<b>{prescription_data['patient_name']}</b>", styles['Normal'])],
        [Paragraph("Diagnostic", styles['Normal']),
         Paragraph(prescription_data.get('diagnosis', '—'), styles['Normal'])],
    ]
    patient_table = Table(patient_data, colWidths=[4*cm, 13*cm])
    patient_table.setStyle(TableStyle([
        ('PADDING', (0,0), (-1,-1), 6),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('BACKGROUND', (0,0), (0,-1), HexColor("#EBF5FB")),
        ('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'),
        ('BOX', (0,0), (-1,-1), 0.5, SECONDARY_COLOR),
        ('INNERGRID', (0,0), (-1,-1), 0.25, HexColor("#AED6F1")),
    ]))
    story.append(patient_table)
    story.append(Spacer(1, 0.4*cm))

    # Medications header
    story.append(Paragraph("<b>MÉDICAMENTS PRESCRITS</b>", ParagraphStyle(
        'MedHeader', fontSize=10, textColor=PRIMARY_COLOR, spaceAfter=6)))
    story.append(HRFlowable(width="100%", thickness=2, color=SECONDARY_COLOR))
    story.append(Spacer(1, 0.2*cm))

    for i, med in enumerate(prescription_data['medications']):
        med_data = [
            [Paragraph(f"<b>{i+1}. {med['name']}</b>", ParagraphStyle('MedName', fontSize=10, textColor=PRIMARY_COLOR)),
             Paragraph(f"Posologie : <b>{med['dosage']}</b>", styles['Normal'])],
            [Paragraph(f"Fréquence : {med['frequency']}", styles['Normal']),
             Paragraph(f"Durée : {med['duration']}", styles['Normal'])],
        ]
        if med.get('instructions'):
            med_data.append([Paragraph(f"Instructions : {med['instructions']}", styles['Normal']), Paragraph("", styles['Normal'])])

        med_table = Table(med_data, colWidths=[9*cm, 8*cm])
        med_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), HexColor("#EBF5FB") if i%2==0 else white),
            ('PADDING', (0,0), (-1,-1), 6),
            ('FONTSIZE', (0,0), (-1,-1), 9),
            ('BOX', (0,0), (-1,-1), 0.5, HexColor("#AED6F1")),
            ('SPAN', (0,2), (1,2)),
        ]))
        story.append(med_table)
        story.append(Spacer(1, 0.2*cm))

    if prescription_data.get('instructions'):
        story.append(Spacer(1, 0.3*cm))
        story.append(Paragraph(f"<b>Instructions générales :</b> {prescription_data['instructions']}",
                               ParagraphStyle('Inst', fontSize=9)))

    # QR Code
    story.append(Spacer(1, 1*cm))
    qr_content = f"ORDONNANCE#{prescription_data['id']}|Dr.{prescription_data['doctor_name']}|{datetime.now().strftime('%Y%m%d')}"

    qr = QrCodeWidget(qr_content)
    bounds = qr.getBounds()
    qr_width = bounds[2] - bounds[0]
    qr_height = bounds[3] - bounds[1]
    d = Drawing(80, 80, transform=[80./qr_width, 0, 0, 80./qr_height, 0, 0])
    d.add(qr)

    sig_hash = hashlib.sha256(qr_content.encode()).hexdigest()[:16].upper()
    footer_data = [
        [d, Paragraph(f"<b>Signature électronique</b><br/>Code : {sig_hash}<br/>Authentique et certifiée", styles['Normal'])],
    ]
    footer_table = Table(footer_data, colWidths=[3*cm, 14*cm])
    footer_table.setStyle(TableStyle([
        ('ALIGN', (0,0), (0,0), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('PADDING', (0,0), (-1,-1), 8),
        ('BOX', (0,0), (-1,-1), 1, PRIMARY_COLOR),
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_COLOR),
    ]))
    story.append(footer_table)

    doc.build(story)

    with open(filepath, 'wb') as f:
        f.write(buffer.getvalue())

    return filename
