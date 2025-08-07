# Azure Cost Optimization: Serverless Billing Records Management

## 📌 Problem Statement

A serverless Azure app stores billing records in **Cosmos DB**, with 2M+ records. It’s read-heavy, but records older than 3 months are rarely accessed. The challenge is to reduce costs **without changing APIs, introducing downtime, or losing data**.

## ✅ Proposed Solution

- **Active Data**: Store only last 3 months in Cosmos DB
- **Archived Data**: Move older records to **Azure Blob Storage**
- **Azure Function**: Automates archival and fallback read
- **Client Read Flow**:
  - Check Cosmos DB
  - If not found, query Blob Storage
  - No API changes required

## 🧠 Architecture Diagram

![Architecture Diagram](architecture/architecture-diagram.png)

## 🔁 Archival Process

- **Trigger**: Timer-based Azure Function (e.g., weekly)
- **Logic**: 
  - Query Cosmos DB for old records
  - Save to Blob Storage (JSON)
  - Delete from Cosmos DB

## 🧪 Fallback Read Logic

If a record isn’t found in Cosmos DB, an Azure Function fetches it from Blob Storage — ensuring seamless access.

## 🧰 Tech Stack

- Azure Cosmos DB (Core SQL)
- Azure Blob Storage (Cool tier)
- Azure Functions (Python or C#)
- Azure Timer Trigger
- Application Insights (for monitoring)

## 📦 Scripts

Check the `/functions` and `/scripts` folders for core implementation logic.

## 💬 AI Usage (ChatGPT)

We used ChatGPT to:
- Brainstorm architecture
- Draft pseudocode and scripts
- Generate documentation

Prompts are included in: `chatgpt_conversation/prompts_used.md`