from pypdf import PdfReader
from pypdf import PdfWriter

reader = PdfReader("schedule-of-benefits.pdf")

#print(len(reader.pages))

metadata = reader.metadata
#print(metadata)

page = reader.pages[0]
text = page.extract_text()

#print(text)

full_text = ""

for page in reader.pages:
    full_text += page.extract_text() + "\n"

print(full_text)

for i, page in enumerate(reader.pages):
    writer = PdfWriter()
    writer.add_page(page)

with open(f"page_{i + 1}.pdf", "wb") as f:
        writer.write(f)