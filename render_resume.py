"""Render the editable Markdown resume with the visual system in DESIGN.md."""
from pathlib import Path
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, HRFlowable, Table, TableStyle

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT
SOURCE = OUTPUT / '朱双泉-AI Agent 全栈开发工程师.md'
TARGET = OUTPUT / '朱双泉-AI Agent 全栈开发工程师.pdf'
TITLE, ROLE = SOURCE.read_text(encoding='utf-8').splitlines()[0].removeprefix('# ').split('｜', 1)
pdfmetrics.registerFont(TTFont('ResumeSC', '/System/Library/Fonts/STHeiti Light.ttc', subfontIndex=1))
pdfmetrics.registerFont(TTFont('ResumeSCBold', '/System/Library/Fonts/STHeiti Medium.ttc', subfontIndex=1))
pdfmetrics.registerFontFamily('ResumeSC', normal='ResumeSC', bold='ResumeSCBold', italic='ResumeSC', boldItalic='ResumeSCBold')
INK = colors.HexColor('#272622')
MUTED = colors.HexColor('#66635d')
ACCENT = colors.HexColor('#98543f')
LINE = colors.HexColor('#e3e0da')
WIDTH = A4[0] - 84
styles = {}
for key, settings in {
    'name': dict(fontSize=28, leading=34, fontName='ResumeSCBold'),
    'role': dict(fontSize=14, leading=22, textColor=ACCENT),
    'meta': dict(fontSize=8.6, leading=12, textColor=MUTED),
    'section': dict(fontSize=11.4, leading=14, fontName='ResumeSCBold', spaceBefore=9, spaceAfter=4, keepWithNext=True),
    'company': dict(fontSize=11, leading=16, fontName='ResumeSCBold'),
    'date': dict(fontSize=9, leading=16, textColor=MUTED, alignment=TA_RIGHT),
    'position': dict(fontSize=9.3, leading=15, textColor=MUTED, spaceAfter=2, keepWithNext=True),
    'project': dict(fontSize=10.5, leading=14, fontName='ResumeSCBold', spaceBefore=2, spaceAfter=2, keepWithNext=True),
    'body': dict(fontSize=9.6, leading=12, spaceAfter=4),
    'bullet': dict(fontSize=9.6, leading=12, leftIndent=9, spaceAfter=2, bulletColor=ACCENT, bulletFontName="Helvetica", allowWidows=0, allowOrphans=0),
    'skill': dict(fontSize=9.5, leading=11.5, leftIndent=9, spaceAfter=1, bulletColor=ACCENT, bulletFontName="Helvetica"),
}.items():
    defaults = dict(fontName='ResumeSC', textColor=INK, wordWrap='CJK', splitLongWords=False)
    defaults.update(settings)
    styles[key] = ParagraphStyle(key, **defaults)


def inline(value):
    value = escape(value.strip())
    value = re.sub(r'\[([^]]+)\]\(((?:https?://|mailto:)[^)]+)\)', r'<link href="\2" color="#98543f">\1</link>', value)
    value = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', value)
    # Give Latin copy native metrics instead of the CJK font's substitute glyphs.
    parts = re.split(r'(<[^>]+>)', value)
    bold = False
    for i, part in enumerate(parts):
        if part == '<b>': bold = True
        elif part == '</b>': bold = False
        elif not part.startswith('<'):
            face = 'Helvetica-Bold' if bold else 'Helvetica'
            parts[i] = re.sub(r'[A-Za-z0-9][A-Za-z0-9 .+/@_-]*', lambda m: f'<font name="{face}">{m.group(0)}</font>', part)
    return ''.join(parts)


def para(text, key='body'):
    return Paragraph(inline(text), styles[key])


def section(text):
    rule = HRFlowable(width='100%', thickness=.55, color=LINE, spaceAfter=5)
    rule.keepWithNext = True
    return [para(text, 'section'), rule]


def page(canvas, doc):
    w, h = A4
    canvas.saveState()
    if doc.page > 1:
        canvas.setFont('ResumeSC', 8)
        canvas.setFillColor(MUTED)
        running_header = para(f'{TITLE}  /  {ROLE}', 'meta')
        running_header.wrap(w-100, 20)
        running_header.drawOn(canvas, 50, h-33)
    canvas.setStrokeColor(LINE)
    canvas.line(50, 31, w-50, 31)
    canvas.setFillColor(MUTED)
    canvas.setFont('Helvetica', 7.5)
    canvas.drawString(50, 19, 'ZHU SHUANGQUAN')
    canvas.drawRightString(w-50, 19, f'{doc.page} / 2')
    canvas.restoreState()


lines = [line.strip() for line in SOURCE.read_text(encoding='utf-8').splitlines() if line.strip()]
story = []
header = Table([[para(TITLE, 'name'), para(ROLE, 'role')]], colWidths=[108, WIDTH-108])
header.setStyle(TableStyle([('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0),('VALIGN',(0,0),(-1,-1),'BOTTOM')]))
story += [header, Spacer(1, 9)]
for line in lines[1:5]:
    story.append(para(line.removesuffix('\\'), 'meta'))

section_title = ''
i = 5
while i < len(lines):
    line = lines[i]
    if line == '---':
        pass
    elif line.startswith('## '):
        section_title = line[3:]
        story.extend(section(section_title))
    elif line.startswith('### '):
        heading = line[4:]
        if lines[i + 1].startswith('**20'):
            position = None
            if section_title == '工作经历':
                heading, position = heading.split('｜', 1)
            if position == 'Dev Leader':
                story.append(PageBreak())
            date = lines[i + 1].strip('*')
            row = Table([[para(heading, 'company'), para(date, 'date')]],
                        colWidths=[WIDTH - 120, 120])
            row.setStyle(TableStyle([
                ('LEFTPADDING', (0, 0), (-1, -1), 0),
                ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                ('TOPPADDING', (0, 0), (-1, -1), 0),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ]))
            row.keepWithNext = True
            story.extend([Spacer(1, 3), row])
            if position:
                story.append(para(position, 'position'))
            i += 1
        else:
            story.append(para(heading, 'project'))
    elif line.startswith('**') and line.endswith('**'):
        story.append(para(line, 'project'))
    elif line.startswith('- '):
        key = 'skill' if section_title == '核心技术能力' else 'bullet'
        story.append(Paragraph(inline(line[2:]), styles[key],
                               bulletText='•'))
    else:
        story.append(para(line))
    i += 1

doc = SimpleDocTemplate(str(TARGET), pagesize=A4, leftMargin=36, rightMargin=36,
                        topMargin=35, bottomMargin=36, title=f'{TITLE} - {ROLE}',
                        author=TITLE)
doc.build(story, onFirstPage=page, onLaterPages=page)
