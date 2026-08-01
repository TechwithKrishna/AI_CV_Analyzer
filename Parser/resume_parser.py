import os

from parser.pdf_parser import read_pdf
from parser.docx_parser import read_docx



def parse_resume(file):

    if file is None:
        return "No file uploaded"


    extension = os.path.splitext(file.name)[1].lower()


    if extension == ".pdf":

        text = read_pdf(file)


    elif extension == ".docx":

        text = read_docx(file)


    else:

        return "Unsupported file format"


    return text