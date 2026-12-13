
from mcp.server.fastmcp import FastMCP


mcp = FastMCP("MCP Prompt Examples")


@mcp.prompt()
def code_review(code: str, language: str = "Python") -> str:
    return f"""
Review the following {language} code.

Evaluate:
- Code quality
- Performance
- Security
- Error handling
- Potential improvements

Provide actionable recommendations.

Code:
{code}
"""


@mcp.prompt()
def technical_explanation(
    topic: str,
    experience_level: str = "beginner"
) -> str:
    return f"""
Explain {topic} to someone with a {experience_level} level
of technical knowledge.

Include:
- Core concepts
- How it works
- Practical applications
- Relevant examples
- Common mistakes
"""


@mcp.prompt()
def api_documentation(
    endpoint: str,
    method: str,
    purpose: str
) -> str:
    return f"""
Generate technical API documentation.

Endpoint: {endpoint}
HTTP Method: {method}
Purpose: {purpose}

Include:
- Endpoint description
- Required parameters
- Request body
- Expected response
- Possible error codes
- Example request
"""


@mcp.prompt()
def sql_query_assistant(
    database_schema: str,
    request: str
) -> str:
    return f"""
Generate an SQL query based on the following database schema
and user request.

Database Schema:
{database_schema}

User Request:
{request}

Return:
- SQL query
- Brief explanation
- Relevant tables and columns
"""


@mcp.prompt()
def data_analysis(
    dataset_description: str,
    analysis_goal: str
) -> str:
    return f"""
Act as a data analysis assistant.

Dataset:
{dataset_description}

Analysis Goal:
{analysis_goal}

Suggest:
- Relevant analytical methods
- Important metrics
- Potential patterns
- Data quality checks
- Recommended visualizations
"""


if __name__ == "__main__":
    mcp.run(transport="stdio")
