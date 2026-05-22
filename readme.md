# AI Personal Assistant

An AI-powered personal assistant platform built using both Open Source Models and Frontier Models.  
This project demonstrates:
- LLM orchestration
- Chat memory
- Streamlit chatbot UI
- Modular AI architecture


## Open Source Assistant
Supports open-source models such as:
- Mistral


via Hugging Face.

## Frontier Model Assistant
Supports hosted APIs such as:
- Gemini

## Core Features
- Chatbot Interface
- Session Memory
- model Switching
- Streamlit Frontend
- Environment-based Configuration



# Setup Instructions

## 1. Clone Repository

```bash
git clone <repo-url>
cd ai-assistant-project
```

---

## 2. Create Virtual Environment

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file:

```env
HUGGINGFACEHUB_API_TOKEN=your_token
OPENAI_API_KEY=your_key
```

---

## 5. Run Application

```bash
streamlit run app.py
```


# Tradeoffs Made

| Decision | Benefit | Tradeoff |
|---|---|---|
| Streamlit UI | Fast development | Limited customization |
| Session memory | Easy implementation | Non-persistent |
| LangChain | Modular architecture | Additional complexity |
| Hosted APIs | Better outputs | Cost |
| OSS models | Lower cost | Lower performance |

---

# What I Would Improve With More Time

## 1. Persistent Memory

Current:
- `st.session_state`

Future:
- Redis
- PostgreSQL
- Vector database

---

## 2. RAG Pipeline

Would add:
- document upload
- embeddings
- vector search
- retrieval pipeline

Possible tools:
- FAISS
- ChromaDB
- Pinecone

---

## 3. Authentication

Would implement:
- JWT auth
- OAuth
- User accounts

---

## 4. Better UI

Move from Streamlit to:
- React
- Next.js
- TailwindCSS

for:
- better scalability
- improved UX
- responsive design

---

## 5. Streaming Responses

Would add:
- token streaming
- typing animation
- SSE/WebSockets

---

## 6. Observability

Would integrate:
- logging
- tracing
- monitoring

Possible tools:
- LangSmith
- Prometheus
- Grafana

---

## 7. Docker + Deployment

Would productionize using:
- Docker
- Kubernetes
- CI/CD pipelines

Deployment targets:
- AWS
- GCP
- Azure

---

# Future Enhancements

- Tool calling
- Agents
- Function calling
- Multi-modal support
- Voice assistant
- File uploads
- Code execution sandbox
- Internet search

---

# Conclusion

This project demonstrates:
- AI application architecture
- LLM integration
- conversational memory
- modular backend design
- OSS vs frontier model comparison

It provides a strong foundation for building production-grade GenAI applications