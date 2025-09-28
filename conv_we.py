from weasyprint import HTML
from PIL import Image


HTML('file:///media/muhammad/DATA/Projects/html_to_image/index.html').write_pdf('output.pdf')

with Image.open('output.pdf') as pdf:
    pdf.save('output.png')