# Semantic Organization of "Opposition" in AMLO's Presidential Discourse: Network Analysis and Discursive Frames

Repository accompanying the B.A. thesis in Linguistics (UAM Iztapalapa): *La organización semántica del discurso presidencial de Andrés Manuel López Obrador: un análisis de redes y marcos discursivos*.

This project examines how the semantic field of the **opposition** is constructed and organized in the daily morning press conferences (*"Las Mañaneras"*) of Mexican President Andrés Manuel López Obrador. Grounded in Frame Semantics, framing theory, Force Dynamics, and Critical Discourse Analysis, it combines Natural Language Processing (NLP) and network analysis to study both lexical recurrences and the relational structure of presidential discourse.

## Overview

In presidential discourse, the opposition functions not merely as a partisan label or an incidental adversary, but as a structural device that organizes conflict, distributes agency, and provides narrative coherence to the Fourth Transformation (*Cuarta Transformación*, 4T). The analysis focuses on three core semantic frames—**disqualification** (*descalificación*), **conflict** (*conflicto*), and **collaboration** (*colaboración*)—and traces the articulating role of key nodes (such as *yo*, *México*, *nosotros*, *gente*, and *Poder Judicial*) across the presidential term.

## Methodological Stages

The workflow spans two complementary stages:

1. **Stage 1 — Exploratory Lexical Recurrence and Co-occurrence Analysis:**
   * Text cleaning, tokenization, stop-word removal, and lemmatization with `spaCy` (`es_core_news_md`) and `NLTK`.
   * Lexical expansion around target terms (*oposición*, *opositor*, *opositores*, among others) via WordNet and vector similarity.
   * Extraction of n-grams (bigrams and trigrams), annual frequency calculations, and probabilistic topic modeling with **LDA** (`gensim`) to inspect thematic trends and co-occurrence matrices.

2. **Stage 2 — Semantic-Structural and Network Analysis:** (https://github.com/vivianaberron/AMLO_Daily_Conferences_UMAP_HDBSCAN)
   * Sentence-level segmentation of monthly text files and semantic embedding generation with `SentenceTransformer` (`all-MiniLM-L6-v2`).
   * Non-linear dimensionality reduction with **UMAP** (`n_components=5`, `metric="cosine"`) and density-based topic discovery with **HDBSCAN** (using dynamic `min_cluster_size` adaptation and explicit noise/*outlier* handling).
   * Semantic network construction and analysis in **Gephi** using **ForceAtlas2** (*LinLog* mode and *Prevent Overlap*) across *Weight*, *Betweenness Centrality*, and *Degree* views colored by modularity class, alongside temporal tracking of frame activation.

## Repository Structure

```text
Opositores_AMLO_NLP-main/
├── data/
│   ├── Archivos_amlo_txt/       # Monthly/period-level concatenated plain-text corpora (.txt)
│   ├── Conferencias_amlo_csv/   # Daily transcripts organized by year and month (.csv)
│   ├── Frecuencias por año/     # Annual lexical frequency tables
│   ├── N-gramas/                # Extracted relevant n-grams by period (.xlsx)
│   └── Tópicos_LDA/             # LDA topic modeling outputs (.json)
├── scripts/
│   ├── concat_module/           # Consolidates daily CSVs into TXT files (concat_text.py)
│   ├── dataframes_module/       # Aggregates annual n-grams and percentages (data_frames_by_year.py)
│   ├── processing_module/       # Preprocessing, n-grams, and initial LDA (text_analysis.py)
│   └── topicmodeling_module/    # Generates and exports LDA topics to JSON (topicosajson.py)
└── README.md
