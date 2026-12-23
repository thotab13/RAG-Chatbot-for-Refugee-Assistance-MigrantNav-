# MigrantNav

A multilingual assistant that helps migrants and asylum seekers in Germany find
and understand EU and German asylum rules. It searches a set of legal documents
stored in a Neo4j knowledge graph and answers in the user's language, using a
language model that runs on your own computer.

> ⚠️ **Information only, not legal advice.** The AI can make mistakes, and the
> bundled documents can be out of date. Confirm anything important with a lawyer
> or an advice centre.
>
> **Dublin III was repealed on 12 June 2026** and replaced by
> [Regulation (EU) 2024/1351](https://eur-lex.europa.eu/eli/reg/2024/1351/oj/eng).
> The documents here still contain Dublin III, which remains relevant only for
> applications registered before that date. The new regulation is not included yet.

## How it works

```
Question in any language
   → language detected, question translated to English   (Qwen 2.5)
   → matching legal passages found by meaning           (Neo4j + nomic-embed-text)
   → answer written in the user's language              (Qwen 2.5)
```

- Questions mentioning children or minors always include Dublin III Article 8.
- Questions naming an article ("What does Article 17 say?") load that article directly.

| Part | Tool |
|---|---|
| Chat interface | Chainlit |
| Language model | Qwen 2.5 7B, through Ollama |
| Embeddings | nomic-embed-text, through Ollama |
| Database | Neo4j |
| Glue code | LangChain |

## Setup

You need Python 3.10+, Docker and [Ollama](https://ollama.com).

```bash
git clone https://github.com/thotab13/RAG-Chatbot-for-Refugee-Assistance-MigrantNav-.git
cd RAG-Chatbot-for-Refugee-Assistance-MigrantNav-

pip install -r requirements.txt
ollama pull qwen2.5:7b
ollama pull nomic-embed-text

cp .env.example .env            # then set NEO4J_PASSWORD in .env
docker compose up -d            # start Neo4j

python -m migrantnav.ingest     # load the documents (first time only)
chainlit run app.py -w          # open http://localhost:8000
```

Running the ingestion again deletes the loaded documents and imports them afresh.

### Sharing a demo

```bash
ngrok http 8000
python scripts/generate_qr.py   # paste the ngrok URL to get a QR code
```

This puts the chatbot on the public internet, and messages then pass through
ngrok. Don't use it for real personal cases.

## Folder structure

```
├── app.py                 chat application
├── chainlit.md            Chainlit welcome page
├── migrantnav/
│   ├── config.py          settings and folder locations
│   ├── ingest.py          load the PDFs into Neo4j
│   └── retriever.py       search the graph
├── data/                  source legal documents (PDF)
├── scripts/
│   └── generate_qr.py     QR code for sharing a demo
├── docker-compose.yml     Neo4j database
├── requirements.txt
└── .env.example           settings template
```

## Documents included

- Dublin III Regulation (EU) No 604/2013
- Charter of Fundamental Rights of the EU
- Stages of the German asylum procedure
- Regulation (EU) 2024/1347 on qualification and subsidiary protection
- Guidance on free movement of EU citizens and their families
- 1951 Refugee Convention and 1967 Protocol

## Known limitations

- Direct article lookup always returns the Dublin III article for numbers 1–49,
  even if the question names another law, such as the Charter.
- Free movement guidance and the Refugee Convention are loaded into the database
  but not yet used when answering general questions.
- Answers do not always name their source.
- Answer quality has not been formally evaluated and will vary by language.
