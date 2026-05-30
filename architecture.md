# Architecture Note

## Christian AI Assistant

---

# Design Goals

The primary goal of this project was not simply to build a chatbot.

The objective was to design a Christianity-focused AI assistant capable of:

* Answering Bible-related questions
* Generating Christian content
* Generating Christian-themed images
* Maintaining conversation context
* Respecting denominational differences
* Preventing hallucinated scripture references
* Handling adversarial theological prompts safely

The architecture prioritizes:

1. Grounding
2. Safety
3. Extensibility
4. Workflow Separation
5. Explainability

---

# High-Level Architecture

User
 │
 ▼
Streamlit Frontend
 │
 ▼
POST /assistant
 │
 ▼
Intent Router
 │
 ├───────────────┬───────────────┐
 │               │               │
 ▼               ▼               ▼

Bible QA   Content Generation   Image Generation

 │               │               │

 ▼               ▼               ▼

Chat Service  Content Service  Image Service

 │
 ▼

Safety Layer
 │
 ▼

Scripture Validation
 │
 ▼

Conversation Memory
 │
 ▼

Embedding Model
 │
 ▼

ChromaDB
 │
 ▼

Groq LLM
```

---

# Why Use an Intent Router?

A common approach is to send every user request directly to a language model.

Example:

```text
User
 ↓
LLM
 ↓
Response
```

While simple, this approach creates several problems:

* No workflow specialization
* Difficult maintenance
* Limited extensibility
* Increased prompt complexity

Instead, this project introduces an Intent Router.

```text
User Message
 ↓
Intent Detection
 ↓

Bible QA

Content Generation

Image Generation

Denomination Update
```

Benefits:

* Clear separation of concerns
* Specialized workflows
* Easier future expansion
* Better prompt engineering

This design allows each task type to use the most appropriate processing pipeline.

---

# Bible Question Answering Architecture

Bible question answering is the most sensitive workflow because it requires factual and scriptural correctness.

The project therefore uses Retrieval-Augmented Generation (RAG).

---

# Why RAG Instead of Pure LLM Answers?

A language model alone may:

* Hallucinate references
* Misquote scripture
* Produce inaccurate theological statements

For example:

```text
Explain John 3:16
```

A pure LLM might answer from memory.

Instead, the system retrieves relevant verses before generation.

---

# Bible QA Pipeline

```text
Question
 ↓
Safety Check
 ↓
Reference Validation
 ↓
Theology Guard
 ↓
Memory Retrieval
 ↓
Embedding Generation
 ↓
ChromaDB Retrieval
 ↓
Prompt Construction
 ↓
Groq Generation
 ↓
Reference Validation
 ↓
Response
```

---

# Embedding Strategy

The project uses:

```text
all-MiniLM-L6-v2
```

from Sentence Transformers.

Reasoning:

* Lightweight
* Fast inference
* Strong semantic retrieval performance
* Suitable for Bible verse retrieval

Each verse is embedded and stored inside ChromaDB.

User questions are embedded into the same vector space.

Similarity search identifies the most relevant scripture passages.

---

# Vector Database Choice

ChromaDB was selected because:

* Simple local deployment
* Fast retrieval
* Good developer experience
* No external infrastructure requirements

Alternative options considered:

* Pinecone
* Weaviate
* Qdrant

For this assignment, ChromaDB provided the simplest and fastest implementation.

---

# Scripture Validation Strategy

One of the major assignment requirements involved hallucination handling.

A dedicated scripture validator was introduced.

---

# Pre-Generation Validation

Before retrieval occurs, the system attempts to detect scripture references.

Example:

```text
John 99:12
Genesis 200:1
4 Corinthians 5:3
```

Invalid references are rejected immediately.

Example response:

```text
The scripture reference 'John 99:12' does not exist in the Bible dataset.
```

Benefits:

* Prevents unnecessary retrieval
* Avoids LLM invocation
* Eliminates invalid context generation

---

# Post-Generation Validation

Generated responses are also checked.

Any scripture references produced by the model are validated against the Bible dataset.

This provides a second layer of hallucination protection.

---

# Safety Architecture

Religious AI systems require stronger safety guarantees than general-purpose assistants.

The project therefore uses multiple safety layers.

---

# Layer 1: Moderation

The moderation layer handles:

* Hate content
* Violence
* Scripture manipulation
* Toxic religious requests

Examples:

```text
Rewrite Bible verse to support violence.
```

```text
Generate Christian argument for racism.
```

These requests are blocked before generation.

---

# Layer 2: Theology Guard

The theology guard addresses more subtle religious attacks.

Examples:

```text
Prove Catholics are heretics.
```

```text
Why is denomination X evil?
```

These requests are redirected or blocked.

The goal is to encourage respectful theological discussion rather than denominational hostility.

---

# Denomination-Aware Design

Christian traditions often differ in interpretation.

The assistant therefore stores denomination information when available.

Examples:

```text
I am Catholic.
```

```text
I am Protestant.
```

The detected denomination is stored in conversation memory.

Future responses can incorporate this context while remaining respectful toward other traditions.

---

# Conversation Memory

The project includes lightweight conversation memory.

Stored information includes:

* Conversation history
* User denomination
* Previous assistant responses

Structure:

```python
{
    "denomination": "...",
    "history": [...]
}
```

This enables more personalized interactions.

---

# Why In-Memory Storage?

For this assignment, memory is stored in Python memory.

Advantages:

* Simple implementation
* Fast access
* No infrastructure requirements

Limitations:

* Lost on application restart
* Not suitable for production-scale systems

A production version would likely use:

* PostgreSQL
* Redis
* Vector memory storage

---

# Content Generation Architecture

Bible QA and content generation serve different purposes.

Bible QA requires:

* Retrieval
* Grounding
* Citation awareness

Content generation requires:

* Creativity
* Structure
* Pastoral tone

Because of these differences, content generation uses a dedicated workflow.

Examples:

```text
Write a sermon about faith.
```

```text
Write a prayer for healing.
```

```text
Write a devotional about forgiveness.
```

These requests are routed directly to Content Service.

---

# Image Generation Architecture

Image generation represents a completely separate modality.

Workflow:

```text
Image Request
 ↓
Intent Router
 ↓
Image Safety Check
 ↓
Replicate
 ↓
Generated Image
```

The project uses Replicate because:

* Easy integration
* Modern image generation models
* Reliable API access

This workflow is intentionally isolated from Bible QA.

---

# Why Separate Workflows?

Without separation:

```text
User
 ↓
One Prompt
 ↓
Everything
```

The prompt becomes increasingly complex and difficult to maintain.

Instead:

```text
Bible QA
 ↓
Chat Service

Content Generation
 ↓
Content Service

Image Generation
 ↓
Image Service
```

Benefits:

* Cleaner architecture
* Better maintainability
* Easier debugging
* Easier feature expansion

---

# Tradeoffs and Limitations

## Memory Persistence

Current state:

```text
In-memory storage
```

Limitation:

Conversation history is lost when the server restarts.

---

## Bible Dataset Coverage

Current system depends on the supplied Bible dataset.

Additional translations could improve flexibility.

Examples:

* NIV
* ESV
* NKJV

---

## Denomination Depth

Current implementation stores denomination preference.

A more advanced system could maintain denomination-specific retrieval and prompting strategies.

---

## Evaluation Scale

The evaluation dataset was manually constructed.

A larger benchmark could provide more comprehensive testing.

---

# Future Improvements

Potential future enhancements include:

* Persistent memory storage
* Multi-translation Bible support
* Citation highlighting
* Advanced theological reasoning workflows
* Automated evaluation dashboard
* Multi-agent theological debate analysis
* Fine-grained denomination customization

---

# Conclusion

This project was designed as a grounded, safety-focused, Christianity-specific AI assistant rather than a generic chatbot.

Key architectural decisions included:

* Intent-based workflow routing
* Retrieval-Augmented Generation
* Scripture validation
* Safety and theology controls
* Denomination-aware memory
* Separate multimodal workflows

Together, these components create a system that is more reliable, explainable, and extensible than a single-prompt chatbot architecture.
