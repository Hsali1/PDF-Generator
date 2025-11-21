from fpdf import FPDF
import pandas as pd

# orientation p = portrait, L = landscape
# unit describes all dimensions will be in millimeters
pdf = FPDF(orientation="P", unit="mm", format="A4")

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
    pdf.set_font(family="Times", style="B", size=12)
    pdf.set_text_color(100,100,100)
    counter += int(row["Pages"])
    for i in range(int(row["Pages"])):
        pdf.add_page()
        pdf.cell(w=0, h=12, txt=row["Topic"], align="L", ln=1)
        pdf.line(10, 20, 200, 20)

print(counter, "pages created")
pdf.output("output.pdf")