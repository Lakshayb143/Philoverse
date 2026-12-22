

<div align="center">
  <h1>🌌 PhiloVerse - Agentic RAG-Powered Philosophical Dialogue Engine</h1>
  <p><i>Reimagining the wisdom of history through intelligent AI agents</i></p>
</div>



<!-- <p align="center">
  <a href="https://github.com/Lakshayb143/philoverse"><img src="https://img.shields.io/github/stars/Lakshayb143/philoverse?style=social" alt="GitHub stars"/></a>
  <a href="https://github.com/Lakshayb143/philoverse/actions"><img src="https://img.shields.io/github/workflow/status/Lakshayb143/philoverse/CI?style=flat-square" alt="CI Status"/></a>
  <a href="https://github.com/Lakshayb143/philoverse/blob/main/LICENSE"><img src="https://img.shields.io/github/license/Lakshayb143/philoverse?style=flat-square" alt="License"/></a>
</p> -->

---
<br>

## 🚀 Project Overview

**Philoverse** is an end-to-end AI agent platform that brings renowned thinkers—like Plato, Aristotle, and Turing—to life. This project demonstrates my capabilities in **LLModelling**, **MLOps**, and **real-time system development**.

- **🎯 Goal:** Interact with historical philosopher personas via AI-driven dialogue.
- **📚 Learnings:** Prompt engineering, LLMOps, RAG, real-time APIs, LangChain/LangGraph.
- **🛠️ Technologies:** Python, FastAPI, MongoDB, WebSockets, Docker, Groq, Opik, LangGraph, LangChain.

---

## Credits

I built this while learning from the [PhiloAgents course](https://github.com/neural-maze/philoagents-course) by The Neural Maze and Decoding ML. The frontend is taken from the course. I wrote the backend myself while following along.

---

## 🧠 Core Features

- **Agentic Simulation Engine**  
  - LLM-powered agents that speak and reason like Plato, Aristotle, Turing.

- **Retrieval-Augmented Generation (RAG)**  
  - Knowledge injection from vector DBs built using Wikipedia or Stanford entries.

- **Efficient API Backend**  
  - Built with FastAPI & Docker, including real-time WebSocket chat + REST endpoints.

- **Smart Memory Management**  
  - Long/short-term memory management via MongoDB for contextual conversation.

- **Production-Ready Infrastructure**  
  - Demonstrates LLMOps with monitoring, prompt versioning, and modular pipeline.

---

## 🛠️ Tech Stack

| Area              | Tools & Libraries                                    |
|-------------------|------------------------------------------------------|
| **LLM + RAG**     | LangGraph, LangChain, Groq API, OpenAI (judging)    |
| **Backend API**   | Python, FastAPI, WebSockets, REST                   |
| **Memory Storage**| MongoDB                                             |
| **MLOps Pipeline**| Docker, Prompt Versioning, Monitoring Tools         |
| **Testing & CI**  | pytest, GitHub Actions                              |
| **Deployment**    | Docker, GroqCloud                                   |

---

## 🎬 Live Demo

Try out the interactive demo (coming soon 🚧) or launch your own locally:

```bash
git clone https://github.com/Lakshayb143/philoverse.git
cd philoverse
docker compose up
# access via localhost:8000 and websocket at /ws/chat
