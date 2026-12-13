# MLOps Lab 07 - RAG

Name: Hana Nasser Mostafa
ID: 231000620

## Simple RAG
Company policy question answering using ChromaDB,
Sentence Transformers, Gemma 3 and Gradio.

## Advanced RAG
Frankenstein question answering using ChromaDB,
Nomic embeddings, Gemma 3 and Gradio.

## Setup

pip install -r requirements.txt
ollama pull gemma3:4b
ollama pull nomic-embed-text

## Simple RAG

python src/ingest_simple.py
python app/main_simple.py

URL: http://127.0.0.1:8000

## Advanced RAG

python src/ingest_advanced.py
python app/main_advanced.py

URL: http://127.0.0.1:8001
