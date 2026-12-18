"""Shared publication leaf for the independent study editions."""
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth

REPO = 'https://github.com/nemonesciat/Arithmetic-Tensor-Geometry'
CC = 'https://creativecommons.org/licenses/by/4.0/'
MIT = REPO + '/blob/main/LICENSE-CODE'
DATE = '17 December 2026'


def publication_page(c, volume, draft, folio, contents):
    c.showPage()
    c.bookmarkPage('publication')
    c.addOutlineEntry('Acknowledgements and rights', 'publication')
    ink, teal, cream, gray = map(HexColor, ['#142F42', '#006B68', '#FFFCF4', '#496274'])
    c.setFillColor(cream)
    c.rect(0, 0, 500, 780, fill=1, stroke=0)

    def line(x, y, text, face='R', size=13, color=ink, url=None):
        w = stringWidth(text, face, size)
        assert x + w <= 470, text
        c.setFont(face, size)
        c.setFillColor(color)
        c.drawString(x, 780-y, text)
        if url:
            c.linkURL(url, (x, 776-y, x+w, 782+size-y), thickness=0)

    def paragraph(y, text):
        row = ''
        for word in text.split():
            if stringWidth((row+' '+word).strip(), 'R', 13) > 430:
                line(34, y, row)
                y += 19
                row = ''
            row = (row+' '+word).strip()
        line(34, y, row)
        return y+29

    line(34, 43, f'VOLUME {volume}    /    READER DRAFT {draft}', 'H', 10, teal)
    line(305, 43, 'Published '+DATE, 'H', 10, teal)
    line(34, 85, 'Acknowledgements and rights', 'B', 22)
    y = paragraph(121, 'This course grew out of a question that nemonesciat kept bringing back to the table. Why does the same sum of squares turn up in so many different measurements? Our thanks to the readers who retraced the arguments and pointed out where a step was missing.')
    y = paragraph(y, 'OpenAI’s ChatGPT (Astra) wrote and illustrated the text under the editorial direction of nemonesciat. Codex helped build and check the editions. Anthropic’s Claude reviewed proofs and examples, proposed corrections and contributed to the research wiki.')
    line(34, y+3, 'Using this book', 'H', 15, teal)
    y = paragraph(y+28, 'You may copy, teach from, translate and adapt the text, figures and PDFs, including for commercial use, under Creative Commons Attribution 4.0 International. Credit the work, link to the source and license, keep the attribution notices and identify any changes.')
    y = paragraph(y, 'The build and check scripts use the MIT License. Keep the copyright and permission notices with copies or substantial portions of the code. Third-party works retain their own terms.')
    line(34, y+3, 'Suggested credit', 'H', 15, teal)
    y = paragraph(y+27, f'What Survives Transformation? Volume {volume}, reader draft {draft}. nemonesciat and contributors, {DATE}. CC BY 4.0.')
    line(34, y-5, REPO, 'H', 12, teal, REPO)
    line(34, y+26, 'Review and corrections', 'H', 15, teal)
    y = paragraph(y+50, 'This independent reader draft is offered without warranty or institutional endorsement. AI-assisted checks and review can miss errors. Verify arguments you rely on, especially those marked unrefereed. Please report corrections with the volume, draft, printed page and heading.')
    assert y < 741, y
    line(34, 751, 'Contents', 'H', 11, teal)
    c.linkRect('', contents, (32, 24, 91, 42), thickness=0)
    for x, label, url in [(113, 'CC BY 4.0', CC), (202, 'MIT License', MIT),
                          (298, 'Wiki', REPO+'/wiki'), (354, 'Corrections', REPO+'/issues')]:
        line(x, 751, label, 'H', 11, teal, url)
    line(443, 751, str(folio), 'H', 11, gray)
