import docx2txt


def read_docx(file):

    text = docx2txt.process(file)

    return text