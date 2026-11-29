# Agent-User Interface Protocol (AG-UI) & High-Performance Canvas Grids

Unified standard integrating the **AG-UI Protocol** (`ag-ui-protocol/ag-ui`) and **Univer Office/Grid Architecture** (`dream-num/univer`) for connecting autonomous AI agents to interactive frontend interfaces and high-volume data canvases.

---

## 1. The Tripartite Agent Protocol Stack

AI agents operate across three distinct boundary protocols:

```text
+------------------------------------------------------------------+
|                          HUMAN USER                              |
+------------------------------------------------------------------+
                                ▲
                                │ AG-UI (Agent-to-User Interface)
                                ▼
+------------------------------------------------------------------+
|                         AI AGENT CORE                            |
+------------------------------------------------------------------+
        │                                                  │
        │ MCP (Model Context Protocol)                     │ A2A (Agent-to-Agent)
        ▼                                                  ▼
+-----------------------+                         +----------------+
|  Tools, APIs & DBs    |                         |  Other Agents  |
+-----------------------+                         +----------------+
```

1. **MCP (Model Context Protocol):** Connects the agent to local tools, databases, and APIs.
2. **A2A (Agent-to-Agent):** Enables agents to collaborate and orchestrate tasks peer-to-peer.
3. **AG-UI (Agent-to-User Interface):** Standardizes real-time bi-directional streaming, Generative UI widgets, client state synchronization, and human-in-the-loop approvals.

---

## 2. Standardized AG-UI Event Schema

AG-UI standardizes event streaming over Server-Sent Events (SSE) or WebSockets:

| Event Type | Direction | Payload & Purpose |
| :--- | :--- | :--- |
| `agent:run:start` | Agent -> Client | Run initialization, session ID, agent model identifier. |
| `agent:thought:stream`| Agent -> Client | Streaming internal reasoning tokens (collapsible in UI). |
| `agent:tool:invoke` | Agent -> Client | Tool call announcement: name, call ID, parameters. |
| `agent:tool:result` | Agent -> Client | Tool execution response, output summary, execution latency. |
| `ui:render` | Agent -> Client | Declarative Generative UI component (`component`, `props`, `key`). |
| `ui:state:patch` | Agent -> Client | JSON Patch (RFC 6902) updating client UI state reactively. |
| `client:user:action` | Client -> Agent | User clicked a button, submitted a form, or approved a tool. |
| `client:state:sync` | Client -> Agent | Client viewport, selection, or local state sync to agent. |
| `agent:run:finish` | Agent -> Client | Terminal event with final token usage and summary status. |

### Generative UI Component Contract:
```json
{
  "event": "ui:render",
  "data": {
    "component": "InteractiveDataGrid",
    "props": {
      "columns": ["ID", "Metric", "Value", "Status"],
      "data": [
        ["svc-01", "P99 Latency", "42ms", "healthy"],
        ["svc-02", "Error Rate", "0.01%", "healthy"]
      ],
      "actions": [
        { "id": "scale_up", "label": "Scale Replicas", "variant": "primary" },
        { "id": "inspect_logs", "label": "Inspect Logs", "variant": "outline" }
      ]
    }
  }
}
```

---

## 3. High-Performance Canvas Data Grids (Univer Architecture)

When rendering massive datasets, tabular data, formulas, or rich documents (Sheets, Docs, Slides, Bases), DOM-based tables collapse under memory and reflow pressure. Follow the **Univer Engine Architecture**:

1. **Canvas-Based Rendering:**
   - Render grid cells and rich text onto an HTML5 Canvas using a 2D rendering pipeline.
   - Avoid creating thousands of HTML table or div nodes.

2. **Web Worker Calculation Engine:**
   - Run formula calculations, dependency graphs, and sorting in background Web Workers.
   - Never block the UI thread during complex dataset recalcs.

3. **Snapshot Model & JSON Mutation Commands:**
   - Maintain a single source of truth document snapshot (`snapshot.json`).
   - All agent and human mutations must be executed through transactional commands (`SetRangeValuesCommand`, `InsertSheetCommand`).
   - Ensures undo/redo history, audit logs, and collaborative multi-user/agent state synchronization.

---

## 4. Operational Best Practices

1. **Zero Raw Markdown for Actionable Decisions:** When an agent requires user approval or parameter selection, emit an interactive `ui:render` component (radio cards, confirmation dialog) instead of unstructured chat prompts.
2. **Optimistic Updates & Reconciliation:** When the user acts on a generative UI element, reflect the local state change immediately while streaming `client:user:action` to the agent.
3. **Graceful Fallback:** If the client host lacks custom Generative UI rendering capabilities, automatically fallback to standardized Markdown and GitHub Flavored Markdown tables.
