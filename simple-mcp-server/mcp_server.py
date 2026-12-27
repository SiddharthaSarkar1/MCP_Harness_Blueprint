from mcp.server.mcpserver import MCPServer
from pydantic import Field

mcp = MCPServer("DocumentMCP", log_level="ERROR")

docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures",
    "outlook.pdf": "This document presents the projected future performance of the system",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment"
}

# Write a tool to read doc
@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string."
)
def read_document(
    doc_id: str = Field(description="ID of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"Document with id {doc_id} id not available.")

    return docs[doc_id]


# Write a tool to edit the doc
@mcp.tool(
    name="edit_document",
    description="Edit the document by replacing a string in the document content by replacing a new string."
)
def edit_document(
    doc_id: str = Field(description="ID of the document that will be edited"),
    old_str: str = Field(description="The text to replace. Must match exactly, including whitespace."),
    new_str: str = Field(description="The new text to insert in place of the old text.")
):
    if doc_id not in docs:
        raise ValueError(f"Document with id {doc_id} id not available.")

    docs[doc_id] = docs[doc_id].replace(old_str, new_str)