from PyPDF2 import PdfReader
#import markdown
#import docx
import os

def read_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

#def read_markdown(file):
#    with open(file, 'r', encoding='utf-8') as f:
#        text = f.read()
#    return markdown.markdown(text)

#def read_txt(file):
#    with open(file, 'r', encoding='utf-8') as f:
#        text = f.read()
#    return text

#def read_docx(file):
#    doc = docx.Document(file)
#    text = ""
#    for paragraph in doc.paragraphs:
#        text += paragraph.text + "\n"
#    return text

def extract_text_from_file(file):
    file_extension = os.path.splitext(file.name)[1].lower()
    
    if file_extension == '.pdf':
        return read_pdf(file)
    #elif file_extension == '.md':
        #return read_markdown(file)
   # elif file_extension == '.txt':
   #     return read_txt(file)
   # elif file_extension == '.docx':
   #     return read_docx(file)
    else:
        raise ValueError("Unsupported file format")