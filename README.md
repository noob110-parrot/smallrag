# smallrag
I played around with LangChain and LangGraph
Local LLM-Powered RAG Experiment

A small Retrieval-Augmented Generation (RAG) project built as a hands-on experiment with LangChain, LangGraph, and locally hosted LLMs.

The project uses a document about photosynthesis as its knowledge source and explores how an LLM can retrieve relevant information from a document before generating an answer.

Most of the core implementation is handwritten, with LangChain and LangGraph used to explore and manage the underlying components and workflow.

Project Objective-

The main goal of this project is to understand the fundamentals of RAG systems and experiment with agent-based workflows rather than build a production-ready application.

Key areas explored:

Document ingestion and processing.
Text chunking and retrieval.
Context-aware question answering.
Integration with locally hosted LLMs.
Workflow orchestration using LangGraph.
Understanding how different components of a RAG pipeline interact.
 Architecture-

The general workflow of the project:

text
       Photosynthesis Document
                |
                v
       Document Processing
                |
                v
          Text Chunking
                |
                v
       Embeddings / Retrieval
                |
                v
         LangGraph Workflow
                |
                v
          Local LLM Agent
                |
                v
          Generated Answer

Tech Stack-
Python – Core programming language.
LangChain – Exploring LLM and retrieval-related components.
LangGraph – Workflow and agent orchestration.
Local LLM – Locally hosted language model for response generation.
Vector Retrieval – Retrieving relevant document context.
Knowledge Source-

The project currently uses a document about Photosynthesis as its knowledge base.

The system uses information from this document to answer user queries, making it a simple environment to experiment with document-based question answering.

 What I Learned-

Through this experiment, I explored:

How a basic RAG pipeline works internally.
How documents can be processed and retrieved as contextual information.
How LangChain components fit into a retrieval workflow.
How LangGraph can be used to structure an agent workflow.
How to integrate a locally hosted LLM into an application.
The importance of understanding the underlying implementation instead of depending entirely on framework abstractions.
Project Status-

Experimental / Learning Project

This is a small personal experiment. The implementation is primarily handwritten and is intended for learning, exploration, and further improvements.

Possible future improvements:

Support multiple documents.
Experiment with different embedding models.
Improve retrieval quality.
Add conversation memory.
Explore more complex LangGraph agent workflows.
Evaluate response quality and retrieval accuracy.
Author-

Built as a personal experiment to explore RAG architectures, LangChain, LangGraph, and local LLM integration.

Built for learning, experimentation, and understanding how RAG systems work under the hood.
