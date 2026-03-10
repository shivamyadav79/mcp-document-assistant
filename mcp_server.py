from mcp.server.fastmcp import FastMCP
from pydantic import Field
mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}


@mcp.tool(
    name="read_doc",
    description="Read a document by its id.",
)
def read_doc(doc_id: str) -> str:
    """Read a document by its id."""
    try:
        return docs[doc_id]
    except KeyError as exc:
        raise ValueError(f"Document not found: {doc_id}") from exc


# TODO: Write a tool to edit a doc
@mcp.tool(
    name="edit_doc",
    description="Edit a document by its id.",
)
def edit_doc(doc_id: str, new_content: str) -> str:
    """Edit a document by its id."""
    if doc_id not in docs:
        raise ValueError(f"Document not found: {doc_id}")
    docs[doc_id] = new_content
    return f"Document {doc_id} updated successfully."
# TODO: Write a resource to return all doc id's
# TODO: Write a resource to return the contents of a particular doc
# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
