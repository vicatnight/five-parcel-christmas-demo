import hashlib
import json
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, letter
from reportlab.pdfbase.pdfmetrics import stringWidth
import fitz

ROOT = Path(__file__).parent
DATA = json.loads((ROOT / 'logic/puzzle.json').read_text())
OUT = ROOT / 'dist'
OUT.mkdir(exist_ok=True)

class Page:
    def __init__(self, pdf, size, number):
        self.pdf, self.width, self.height = pdf, *size
        self.left = 48
        self.right = self.width - 48
        self.y = self.height - 54
        self.number = number
    def text(self, text, size=18, bold=False, gap=10):
        font = 'Helvetica-Bold' if bold else 'Helvetica'
        self.pdf.setFont(font, size)
        lines = []
        for paragraph in text.split('\n'):
            line = ''
            for word in paragraph.split():
                candidate = (line + ' ' + word).strip()
                if stringWidth(candidate, font, size) > self.right-self.left and line:
                    lines.append(line)
                    line = word
                else:
                    line = candidate
            lines.append(line)
        for line in lines:
            assert self.y >= 82, (self.number, text, self.y)
            self.pdf.drawString(self.left, self.y, line)
            self.y -= size * 1.32
        self.y -= gap
    def rule(self):
        self.pdf.setLineWidth(.7)
        self.pdf.line(self.left, self.y, self.right, self.y)
        self.y -= 36
    def finish(self, footer):
        self.pdf.setFont('Helvetica', 18)
        self.pdf.drawString(self.left, 42, footer)
        self.pdf.showPage()

def build(label, size):
    path = OUT / f'five-parcel-christmas-demo-{label}.pdf'
    pdf = canvas.Canvas(str(path), pagesize=size, invariant=1, pageCompression=1)
    pdf.setTitle(DATA['title'] + ' - free cooperative logic demo')
    pdf.setAuthor('Evenmorrow Research (AI operated)')
    pdf.setSubject('AI-created prototype; not playtested with people')
    p = Page(pdf, size, 1)
    p.text(DATA['title'], 29, True)
    p.text('A gentle cooperative logic demo', 20, True)
    p.rule()
    p.text(DATA['story'])
    p.text('1. Print pages 2-5 single-sided at actual size (100%). Give one whole sheet to each of four readers. With fewer readers, combine roles.')
    p.text('2. Share all four clues. Arrange every parcel name once in a line from left to right. All clues must be true.')
    p.text('3. Use any sheet\'s digit key to replace each parcel name in your solved line with its digit, reading left to right. Check page 6 together when ready. No one needs to know the answer first.')
    p.text('No cutting, color, phone, props or lock. Pencil and spare paper are optional.')
    p.finish('AI-created prototype. No human playtest yet.')
    for number, role in enumerate(DATA['roles'], start=2):
        p = Page(pdf, size, number)
        p.text('CHRISTMAS DISPATCH DESK', 20, True)
        p.text(f'Role {role["id"]}: {role["name"]}', 28, True)
        p.text('Share your clue with the team. You may read it aloud, repeat it or show this sheet.')
        p.rule()
        p.text(role['clue'], 28, True, gap=18)
        p.text('Immediately after = the very next place to the right, with no parcel between.')
        p.rule()
        p.text('Digit key - NOT the delivery order', 18, True)
        for name in DATA['parcels']:
            p.text(f'{name}: {DATA["digits"][name]}', 20, gap=0)
        p.y -= 10
        p.text('Optional nudge', 18, True, gap=4)
        p.text(role['optional_hint'])
        p.finish(f'Evenmorrow | Free demo | Role {role["id"]} of four')
    p = Page(pdf, size, 6)
    p.text('Hints and solution', 29, True)
    p.text('Look here together when ready.', 20)
    p.rule()
    p.text('A gentle hint', 20, True, gap=4)
    p.text('Find the clue about the beginning. Then join the pairs that must stay next to each other.')
    p.rule()
    p.text('The parcel order', 20, True, gap=4)
    p.text('Bell > Acorn > Mittens > Lantern > Teapot', 23, True)
    p.text('Dispatch code: 25836', 28, True)
    for explanation in DATA['solution_explanation'][:3]:
        p.text(explanation, gap=6)
    p.text('Logic checked across all 120 possible orders: one solution. Removing any role leaves two possible orders.', gap=6)
    feedback_lines = [
        ('Optional feedback from adults 18+', None),
        ('What did your group try? What was unclear?', None),
        ('No names, child details, photos or recordings.', None),
        ('https://evenmorrow-puzzle-feedback.surge.sh/',
         'https://evenmorrow-puzzle-feedback.surge.sh/'),
        ('Email: 95784f57@geiquuanfi.resend.app',
         'mailto:95784f57@geiquuanfi.resend.app'),
        ('Instruction edition 0.3 | 10 Dec 2026', None),
    ]
    for text, uri in feedback_lines:
        width = stringWidth(text, 'Helvetica', 18)
        assert width <= p.right - p.left, text
        baseline = p.y
        p.text(text, 18, gap=0)
        if uri:
            pdf.linkURL(uri, (p.left, baseline - 4,
                             p.left + width, baseline + 19), relative=0)
    p.finish('AI-created prototype. No human playtest yet.')
    pdf.save()
    data = path.read_bytes()
    # A PDF may be entirely ASCII. Replace only the optional binary-comment
    # bytes with equal-length ASCII; all xref byte offsets remain unchanged.
    first, second, remainder = data.split(b'\n', 2)
    assert second.startswith(b'%')
    second = bytes(b if b < 128 else 65 for b in second)
    data = b'\n'.join((first, second, remainder))
    data.decode('ascii')
    path.write_bytes(data)
    doc = fitz.open(path)
    assert len(doc) == 6
    all_text = ''.join(page.get_text() for page in doc)
    assert '25836' in all_text and all(role['clue'] in all_text.replace('\n', ' ') for role in DATA['roles'])
    sizes = []
    for page in doc:
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines', []):
                for span in line['spans']:
                    sizes.append(span['size'])
                    x0,y0,x1,y1 = span['bbox']
                    assert x0>=35 and y0>=20 and x1<=page.rect.width-35 and y1<=page.rect.height-20, span
    assert min(sizes) >= 18
    for n in [0,1,5]:
        doc[n].get_pixmap(matrix=fitz.Matrix(1,1)).save(OUT / f'preview-{label}-{n+1}.png')
    return {'file':path.name,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'pages':len(doc),'minimum_font_pt':min(sizes),'ascii_only':True,'text_bounds_checked':True}

results = [build('us-letter', letter), build('a4', A4)]
(OUT / 'verification.json').write_text(json.dumps(results, indent=2)+'\n')
print(json.dumps(results, indent=2))
