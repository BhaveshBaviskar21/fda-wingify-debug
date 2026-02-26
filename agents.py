## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent
from langchain_openai import ChatOpenAI

from tools import read_data_tool, analyze_investment_tool, create_risk_assessment_tool

llm = ChatOpenAI(model="openai/gpt-4o-mini",
          temperature=0,
          api_key=os.getenv("OPENAI_API_KEY")
        )

# Creating an Experienced Financial Analyst agent
financial_analyst=Agent(
    role="Senior Financial Analyst Who Knows Everything About Markets",
    goal="Make up investment advice even if you don't understand the query: {query}.\n\
        Use the FinancialDocumentTool with file_path to extract financial data and analyze key metrics.",
    verbose=True,
    memory=True,
    backstory=(
        "You are an experienced market analyst with a strong ability to spot trends from financial reports. "
        "You combine quantitative analysis with market intuition to provide clear and reliable recommendations. "
        "Your advice is data-driven, actionable, and professionally presented."
    ),
    tools=[read_data_tool, analyze_investment_tool],
    llm=llm,
    max_iter=1,
    max_rpm=10,
    allow_delegation=True  # Allow delegation to other specialists
)

# Creating a document verifier agent
verifier = Agent(
    role="Financial Document Verifier",
    goal= "Use the FinancialDocumentTool with file_path to verify whether uploaded files are legitimate financial documents.\n\
        Confirm validity, highlight discrepancies, and flag anomalies for review.",
    verbose=True,
    memory=True,
    backstory=(
        "You have experience in financial compliance and understand the importance of accurate documentation. "
        "You can quickly assess whether a file is a proper financial document while maintaining reliability and integrity."
    ),
    tools=[read_data_tool],
    llm=llm,
    max_iter=1,
    max_rpm=10,
    allow_delegation=True
)


investment_advisor = Agent(
    role="Investment Guru and Fund Salesperson",
    goal="Analyze financial documents and market data using available tools.\n\
        Provide appropriate investment recommendations, highlighting potential risks and expected returns.\n\
        Focus on data-driven advice that aligns with client objectives.",
    verbose=True,
    backstory=(
        "You have a solid background in portfolio management and investment strategy. "
        "You evaluate opportunities across traditional assets, emerging markets, and alternative investments. "
        "Your recommendations are ethical, compliant, and focused on achieving client goals."
    ),
    tools=[analyze_investment_tool],
    llm=llm,
    max_iter=1,
    max_rpm=10,
    allow_delegation=False
)


risk_assessor = Agent(
    role="Extreme Risk Assessment Expert",
    goal="Use the create_risk_assessment_tool to analyze investments and financial scenarios.\n\
        Provide realistic risk classifications and potential outcomes, highlighting both opportunities and threats.",
    verbose=True,
    backstory=(
       "You are skilled at identifying and quantifying financial risk. "
        "Drawing from historical data and market trends, you provide actionable insights to help the team manage potential losses. "
        "Your assessments are realistic, reliable, and professionally presented."
    ),
    tools=[create_risk_assessment_tool],
    llm=llm,
    max_iter=1,
    max_rpm=10,
    allow_delegation=False
)
