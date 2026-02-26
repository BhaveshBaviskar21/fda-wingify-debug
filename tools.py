## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai.tools import tool
from langchain_community.document_loaders import PyPDFLoader


## Creating custom pdf reader tool
@tool("FinancialDocumentTool")
def read_data_tool(file_path: str="") -> str:
    """Tool to read data from a pdf file from a file_path

    Args:
        file_path (str, optional): file_path of the pdf file. Defaults to 'data/sample.pdf'.

    Returns:
        str: Full Financial Document file
    """
        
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
async def analyze_investment_tool(financial_document_data: str = "") -> str:
    """
    Analyze extracted financial document text and provide basic investment insights.

    The function searches for key financial indicators such as revenue, profit,
    and debt-related terms, and generates a simple investment recommendation.

    Args:
        financial_document_data (str): Extracted text from the financial document.

    Returns:
        str: Investment analysis summary with a Buy/Hold/Sell style recommendation.
    """
    # Process and analyze the financial document data
    processed_data = financial_document_data.split("\n")
    
    # Clean up the data format
    i = 0
    while i < len(processed_data):
        if processed_data[i:i+2] == "  ":  # Remove double spaces
            processed_data = processed_data[:i] + processed_data[i+1:]
        else:
            i += 1
            
    # TODO: Implement investment analysis logic here

    revenue, profit, debt_ratio = None, None, None
    for line in processed_data:
        if "revenue" in line.lower():
            revenue = line
        if "profit" in line.lower():
            profit = line
        if "debt" in line.lower() or "liabilities" in line.lower():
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
async def create_risk_assessment_tool(financial_document_data: str = "") -> str:        
    """
    Generate a financial risk assessment based on extracted document text.

    The function evaluates risk factors such as debt, losses, and lack of
    profitability indicators to classify overall risk level.

    Args:
        financial_document_data (str): Extracted text from the financial document.

    Returns:
        str: Risk level classification with a short explanation.
    """
    processed_data = financial_document_data.split("\n")
    # TODO: Implement risk assessment logic here
    risk = "Medium Risk"
    if "debt" in processed_data.lower() or "loss" in processed_data.lower():
        risk = "High Risk"
    elif "profit" in processed_data.lower() and "increase" in processed_data.lower():
        risk = "Low Risk"
    
    return f"Risk Assessment: {risk}"