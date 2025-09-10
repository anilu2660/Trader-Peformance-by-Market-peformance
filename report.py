from fpdf import FPDF

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 14)
        self.cell(0, 10, 'Trader Performance by Market Sentiment - Data Analysis Report', ln=True, align='C')
        self.ln(10)

    def section_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, ln=True)
        self.ln(5)

    def section_body(self, text):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 8, text)
        self.ln()

pdf = PDFReport()
pdf.add_page()

pdf.section_title("Overview")
pdf.section_body("""This report explores trader performance under varying market sentiments such as 'Extreme Greed', 'Greed', 'Neutral', 'Fear', and 'Extreme Fear'.
Visualizations and metrics are analyzed to understand how sentiment affects trader profitability, behavior, and decision-making.""")

pdf.section_title("Key Insights from Visualizations")

pdf.section_body("""1. Closed PnL Distribution by Sentiment:
- Wide distribution with heavy tails.
- 'Greed' and 'Extreme Greed' have higher median profits.""")
pdf.image("outputs/closed.png", w=180)

pdf.section_body("""2. Average Trader PnL by Sentiment:
- 'Extreme Greed' shows highest average profit.
- Lowest in 'Extreme Fear'.""")
pdf.image("outputs/Average trader.png", w=180)

pdf.section_body("""3. Number of Trades by Sentiment:
- Most trades during 'Fear'.
- Fewer trades in 'Extreme Fear'.""")
pdf.image("outputs/No of trades.png", w=180)

pdf.section_body("""4. PnL Distribution (Non-Zero):
- Concentrated around small gains/losses.
- Some extreme values seen in both directions.""")
pdf.image("outputs/Non_zero PNL.png", w=100)

pdf.section_body("""5. Total USD Volume by Sentiment:
- Highest volume during 'Fear'.
- Lowest in 'Extreme Fear' and 'Neutral'.""")
pdf.image("outputs/Total trade volume.png", w=180)

pdf.section_body("""6. Win Rate by Sentiment:
- Highest in 'Extreme Greed'.
- Lowest in 'Extreme Fear'.""")
pdf.image("outputs/win rate.png", w=180)

pdf.section_title("Summary & Recommendations")
pdf.section_body("""- Performance peaks during 'Extreme Greed'.
- 'Fear' markets are active but not always profitable.
- Emotional phases lead to poor outcomes - manage risk accordingly.

- Adapt trading strategies to sentiment for better performance.""")

pdf.output("ds.report.pdf")
