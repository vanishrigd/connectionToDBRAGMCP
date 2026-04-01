
# RAG System with SQL Databases via MCP

This project demonstrates a Retrieval-Augmented Generation (RAG) system that interacts with multiple structured databases using a Streamlit frontend. The system interprets natural language queries, retrieves data from different SQL tables (Product, Order, Invoice, and Billing) through MCP (Model Context Protocol) tools, and returns a structured response.

## Architecture Overview

The system is composed of the following components:

1.  **Streamlit Frontend (`app.py`):** Provides a simple web interface for users to enter their natural language queries.
2.  **Orchestrator (`orchestrator.py`):** Receives the user query and breaks it down into a series of steps. It calls the appropriate MCP tools in sequence to retrieve the required information.
3.  **FastMCP Server (`mcp_server.py`):** An API layer built with FastAPI that exposes the database query functions as REST endpoints. This acts as the bridge between the orchestrator and the database tools.
4.  **Database Tools (`tools.py`):** A collection of Python functions that directly interact with the SQLite database. Each function is responsible for a specific query, such as searching for a product or retrieving billing status.
5.  **SQLite Database (`rag_database.db`):** A relational database containing the structured data in four tables: `Product`, `Order`, `Invoice`, and `Billing`.

The workflow is as follows:
1.  The user enters a query in the Streamlit app.
2.  The orchestrator receives the query and, for the demo, follows a pre-defined plan to resolve it.
3.  The orchestrator makes a series of HTTP requests to the FastMCP server.
4.  The FastMCP server calls the appropriate tool functions, which query the database.
5.  The results are returned up the chain, and the orchestrator synthesizes a final answer for the user.

## How to Run the Project

Follow these steps to set up and run the project:

### 1. Set Up the Database

First, you need to create and populate the SQLite database. Run the following command in your terminal from the `connectToDB` directory:

```bash
python setup_database.py
```
This will create a `rag_database.db` file in the same directory, with all the necessary tables and mock data.

### 2. Run the MCP Server

Next, start the FastMCP server. This will expose the database tools as an API.

```bash
uvicorn mcp_server:app --reload
```
The server will be running at `http://127.0.0.1:8000`.

### 3. Run the Streamlit App

Finally, in a **new terminal window**, run the Streamlit frontend:

```bash
streamlit run app.py
```
This will open the web interface in your browser, where you can interact with the RAG system.

### Example Query

Once the app is running, you can use the default query to test the system:
"What's the billing status for the latest invoice on my order of 'SuperWidget'?"

This will trigger the full RAG pipeline, from product search to billing status retrieval, and display the final answer.
