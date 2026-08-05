# Security Enhancements for Enterprise-Ready RAG Pipeline

Design specification for adding safety guardrails, input validation, secure computation tools, and production API authentication to the LangGraph RAG application.

## 1. LangGraph Security Guardrails

We will introduce input and output safety checks into the state graph workflow to prevent prompt injection and hallucinations.

### Graph State Extensions
We will update `AgentState` in `app/graph/state.py` to include:
- `is_safe` (Optional[bool]): Indicates whether the query is safe from prompt injection.
- `is_grounded` (Optional[bool]): Indicates whether the LLM generation is grounded in retrieved documents.

### Workflow Architecture
The routing flow will be modified as follows:

```mermaid
graph TD
    START([START]) --> GuardInput[guard_input]
    GuardInput --> IsSafe{Is Safe?}
    IsSafe -- No --> END([END])
    IsSafe -- Yes --> CheckIntent[check_intent]
    
    CheckIntent --> Route{Route Decision}
    Route -- tool --> ExecuteTool[execute_tool]
    Route -- RAG --> Retrieve[retrieve]
    
    ExecuteTool --> END
    
    Retrieve --> Rerank[rerank]
    Rerank --> Generate[generate]
    Generate --> GuardOutput[guard_output]
    
    GuardOutput --> IsGrounded{Is Grounded?}
    IsGrounded -- Yes --> END
    IsGrounded -- No --> END
```

### Safety Evaluators
- **Input Guardrail (`guard_input`)**: Uses a lightweight LLM checker with a strict prompt instructing it to evaluate if the query is safe or attempting prompt injection, jailbreaking, or unauthorized behavior.
- **Output Guardrail (`guard_output`)**: Compares the generated answer against the retrieved text chunks to verify factuality. If hallucinations are detected, returns a fallback statement: *"I apologize, but I could not verify this answer in the source documents."*

---

## 2. Secure Calculator Tool

The current calculator tool uses Python's native `eval()` function, representing a high-severity Remote Code Execution (RCE) risk.

### Solution
Replace `eval` with a safe Abstract Syntax Tree (AST) evaluator in `app/tools.py` that only allows basic mathematical operations:
- Supported operators: Add, Sub, Mult, Div, Pow, USub, UAdd.
- No access to arbitrary builtins, modules, or attributes.

---

## 3. Production API Security

To prevent unauthorized endpoint access and secure the server:
- **API Key Authentication**: Add an API key requirement to FastAPI endpoints via header validation (`X-API-Key`).
- **Secure Error Handling**: Replace traceback/exception details in HTTP 500 error responses with generic message logs to prevent system information disclosure.
- **CORS Configuration**: Restrict allowed CORS origins via config setting instead of leaving it unconfigured.
