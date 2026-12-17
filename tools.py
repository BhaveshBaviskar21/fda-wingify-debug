## Importing libraries and files
import os
import re
from dotenv import load_dotenv
load_dotenv()

from crewai.tools import tool
from langchain_community.document_loaders import PyPDFLoader


def _clean_lines(financial_document_data: str) -> list[str]:
    """Split extracted text into non-empty lines with repeated whitespace collapsed."""
    lines = []
    for line in financial_document_data.split("\n"):
        line = re.sub(r"\s+", " ", line).strip()
        if line:
            lines.append(line)
    return lines


## Creating custom pdf reader tool
@tool("FinancialDocumentTool")
def read_data_tool(file_path: str = "data/sample.pdf") -> str:
    """Tool to read data from a pdf file from a file_path

    Args:
        file_path (str, optional): file_path of the pdf file. Defaults to 'data/sample.pdf'.

    Returns:
        str: Full Financial Document file
    """
    if not file_path or not os.path.exists(file_path):
        return f"Error: file not found at '{file_path}'"

    pdf_data = PyPDFLoader(file_path)
    docs = pdf_data.load_and_split()

    full_report = ""
    for data in docs:
        # Clean and format the financial document data
        content = data.page_content
        content = content.replace("\n\n", "\n").strip()
        full_report += content + "\n"

    return full_report


## Creating Investment Analysis Tool
@tool("InvestmentTool")
def analyze_investment_tool(financial_document_data: str = "") -> str:
    """
    Analyze extracted financial document text and provide basic investment insights.

    The function searches for key financial indicators such as revenue, profit,
    and debt-related terms, and generates a simple investment recommendation.

    Args:
        financial_document_data (str): Extracted text from the financial document.

    Returns:
        str: Investment analysis summary with a Buy/Hold/Sell style recommendation.
    """
    processed_data = _clean_lines(financial_document_data)

    revenue, profit, debt_ratio = None, None, None
    for line in processed_data:
        lower = line.lower()
        if revenue is None and "revenue" in lower:
            revenue = line
        if profit is None and ("profit" in lower or "net income" in lower):
            profit = line
        if debt_ratio is None and ("debt" in lower or "liabilities" in lower):
            debt_ratio = line

    analysis = "Investment Analysis Report:\n"
    analysis += f"Revenue Insight: {revenue or 'Not Found'}\n"
    analysis += f"Profit Insight: {profit or 'Not Found'}\n"
    analysis += f"Debt Ratio Insight: {debt_ratio or 'Not Found'}\n"

    # Basic recommendation logic
    if profit and "increase" in profit.lower():
        recommendation = "Recommendation: Consider buying or holding stocks."
    else:
        recommendation = "Recommendation: Be cautious, consider holding or selling."

    analysis += recommendation
    return analysis


## Creating Risk Assessment Tool
@tool("RiskTool")
def create_risk_assessment_tool(financial_document_data: str = "") -> str:
    """
    Generate a financial risk assessment based on extracted document text.

    The function evaluates risk factors such as debt, losses, and lack of
    profitability indicators to classify overall risk level.

    Args:
        financial_document_data (str): Extracted text from the financial document.

    Returns:
        str: Risk level classification with a short explanation.
    """
    text = financial_document_data.lower()

    risk_signals = [term for term in ("net loss", "operating loss", "impairment", "default", "going concern") if term in text]
    positive_signals = [term for term in ("profit increase", "revenue growth", "record revenue", "increase") if term in text]

    if risk_signals:
        risk = "High Risk"
        reason = f"risk indicators found: {', '.join(risk_signals)}"
    elif "profit" in text and positive_signals:
        risk = "Low Risk"
        reason = f"profitability with positive indicators: {', '.join(positive_signals)}"
    else:
        risk = "Medium Risk"
        reason = "no strong positive or negative indicators found"

    return f"Risk Assessment: {risk} ({reason})"
