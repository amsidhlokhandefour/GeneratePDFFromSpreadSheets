from pandas import pandas
from fpdf import FPDF

def main():
    df = pandas.read_excel("data.xlsx")
    #print(df)
    for index, row in df.iterrows():
        pdf = FPDF(orientation="P", unit="pt", format="A4")
        pdf.add_page()

        pdf.set_font(family="Times", size=24, style="B")
        pdf.cell(w=0, h=50, txt=row["name"], align="C", ln=1)

        for column in df.columns[1:]:
            pdf.set_font(family="Times", size=14, style="B")
            pdf.cell(w=100, h=25, txt=f"{column.title()}:")

            pdf.set_font(family="Times", size=14)
            pdf.cell(w=0, h=25, txt=str(row[column]), ln=1)


        print(f"Creating pdf for {row['name']}...")
        pdf.output(f"pdfs/{row['name']}.pdf")

if __name__ == "__main__":
    main()


