# Secure Knowledge Assistant

## Question-answering workflow

The diagram shows how the assistant answers a policy question. Each search uses the caller's original key. A rewrite changes the search wording, while the evidence check and final answer use the original question.

```mermaid
flowchart TD
    Q[Original question] --> R[Search permitted passages and rank matches]
    R --> E{Do the passages answer the whole question?}
    E -->|Yes| A[Draft answer and select supporting passages]
    A --> V{Answer and valid passage references?}
    V -->|Yes| C[Return answer with document and section citations]
    V -->|No| F[Return I don't know with no citations]
    E -->|No| T{Already retried?}
    T -->|No| W[Rewrite the search query once]
    W --> R
    T -->|Yes| F
```
