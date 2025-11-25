from pdf2docx import Converter

pdf_file = 'input_file' #input the name of the pdf that you want to convert
docx_file = 'output.docx' #choose the name of the output file

cv = Converter(pdf_file)
cv.convert(docx_file)
cv.close()