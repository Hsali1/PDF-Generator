from fpdf import FPDF
import pandas as pd

# orientation p = portrait, L = landscape
# unit describes all dimensions will be in millimeters
pdf = FPDF(orientation="P", unit="mm", format="A4")
pdf.set_auto_page_break(auto=False, margin=0)

# print(type(pdf))

# parse csv data using pandas
df = pd.read_csv("topics.csv")
# print(df)

"""
- each row in df.iterrows() is a dictionary
    print(row["Topic"] will print the topic column
- w=0 means the width of the cell will expand until the end of page
- border=1 shows us the border width of the cell.
- ln is a breakline. ln=1 means the next cell will be added to the next line.
  ln=0 means the cell will be added after the width ends.
- h = height. need to set it as the sme size as the font size.
- txt is the text we put in the cell
"""
counter = 0 # counter to make sure page number is correct.
for index, row in df.iterrows():
    # create main page
    counter += int(row["Pages"])
    pdf.add_page()
    # create header
    pdf.set_font(family="Times", style="B", size=12)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(w=0, h=12, txt=row["Topic"], align="L", ln=1)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    # create body
    pdf.ln(260)
    # create footer
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.set_font(family="Times", style="I", size=7)
    pdf.set_text_color(180, 180, 180)
    pdf.cell(w=0, h=10, txt=row["Topic"], align="R")
    # create secondary pages
    for i in range(int(row["Pages"]) - 1):
        pdf.add_page()
        pdf.ln(271)
        # create footer
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.cell(w=0, h=10, txt=row["Topic"], align="R")

print(counter, "pages created")
pdf.output("output.pdf")