## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier, investment_advisor, risk_assessor

## Creating a task to help solve user's query
analyze_financial_document = Task(
    description=(
        "Analyze the verified financial document at {file_path}. "
        "Extract key financial metrics and summarize the company’s financial performance. "
        "Identify revenue trends, profitability indicators, cost structure, liquidity position, "
        "and leverage levels if available. "
        "Highlight any year-over-year growth, declining performance, or unusual financial patterns. "
        "If numerical values are present, reference them in the analysis."
    ),
    expected_output=(
        "A structured financial analysis report containing:\n"
        "- Revenue Summary: Values and trend (increasing/decreasing/stable)\n"
        "- Profitability: Net profit, operating margin, or available indicators\n"
        "- Liquidity Position: Cash, current assets vs current liabilities (if available)\n"
        "- Leverage: Debt levels or debt-to-equity insights\n"
        "- Key Observations: Bullet points highlighting major financial strengths and weaknesses"
    ),
    agent=financial_analyst,
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description=(
        "Based on the financial analysis results, provide an investment recommendation. "
        "Evaluate profitability, growth stability, debt exposure, and liquidity. "
        "Determine whether the asset or company represents a Buy, Hold, or Sell opportunity. "
        "Support the recommendation with clear financial reasoning and reference the extracted metrics. "
        "Consider both short-term and long-term investment perspectives."
    ),
    expected_output=(
        "A structured investment recommendation report containing:\n"
        "- Recommendation: Buy / Hold / Sell\n"
        "- Investment Horizon: Short-term / Long-term / Both\n"
        "- Supporting Factors: Key financial reasons for the recommendation\n"
        "- Potential Upside: Growth drivers or positive indicators\n"
        "- Potential Downsides: Financial risks or constraints"
    ),
    agent=investment_advisor,
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description=(
        "Perform a financial risk assessment using the analyzed document at {file_path}. "
        "Identify risks related to high debt, declining revenue, low profitability, "
        "cash flow instability, or weak liquidity. "
        "Classify the overall financial risk level and explain the contributing factors. "
        "If data is limited, state assumptions clearly and base the risk level on available indicators."
    ),
    expected_output=(
        "A structured risk assessment report containing:\n"
        "- Overall Risk Level: Low / Medium / High\n"
        "- Credit Risk: Assessment based on debt and liabilities\n"
        "- Liquidity Risk: Ability to meet short-term obligations\n"
        "- Profitability Risk: Stability of earnings\n"
        "- Key Risk Drivers: Bullet points explaining major risks\n"
        "- Mitigation Considerations: Optional suggestions to reduce risk"
    ),
    agent=risk_assessor,
    async_execution=False,
)

    
verification = Task(
    description=(
        "Access the uploaded file located at {file_path} using the available tools. "
        "Determine whether the document is a valid financial document. "
        "Look for the presence of financial statements such as income statements, "
        "balance sheets, cash flow statements, notes to accounts, or structured numerical tables. "
        "Check for accounting terminology including revenue, expenses, assets, liabilities, "
        "equity, profit, EBITDA, operating income, or financial ratios. "
        "If the content is not financial in nature, clearly state the reason."
    ),
    expected_output=(
        "A structured verification report containing:\n"
        "- Document Type: Financial / Not Financial\n"
        "- Detected Financial Elements: List of financial terms or sections found\n"
        "- Confidence Level: High / Medium / Low\n"
        "- Rationale: Short explanation supporting the decision"
    ),
    agent=verifier,
    async_execution=False
)