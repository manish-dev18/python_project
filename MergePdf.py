# Merge the Pdf

from pypdf import PdfWriter
import os

merger = PdfWriter()
files = [file for file in os.listdir() if file.endswith(".pdf")]

for pdf in ["Btech-8th.pdf", "CV.pdf"]:
    merger.append(pdf)

merger.write("new-pdf.pdf")