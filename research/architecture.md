

\# ClassVerse System Architecture



\## High-Level Workflow



1\. \*\*Topic Selection:\*\* User selects a classroom or student-life topic.

2\. \*\*Conversation Simulation:\*\* Four LLM-powered student agents generate bounded Romanized Bangla-English dialogue in fixed turn order.

3\. \*\*Conversation Storage:\*\* Messages and generation metadata are saved as JSON.

4\. \*\*Conventional NLP Analysis:\*\* Independent Python components analyze language composition, sentiment, topic relevance, and repetition.

5\. \*\*Decision/Aggregation:\*\* Ordinary application logic gathers the component outputs for presentation. This is not an additional LLM agent.

6\. \*\*Dashboard:\*\* Frontend displays the classroom conversation and analysis results.

7\. \*\*Research Evaluation:\*\* Human annotations are compared with automated outputs using classification metrics and error analysis.



\## Components



| Component | Responsibility | LLM-powered? |

|---|---|---|

| Rafi, Mira, Sami, Nila | Generate student conversation turns | Yes |

| Language Analyst | Supporting language/code-mixing identification | No |

| Sentiment Analyst | Sentiment classification | No |

| Topic Analyst | Topic relevance classification | No |

| Repetition Analyst | Exact and semantic repetition detection | No |

| Decision/Aggregation Logic | Combine analysis outputs for display | No |

| Human Annotators | Create reference labels for evaluation | Human |



\## Data Flow



The conversation generator writes raw message text and metadata.



The analysis pipeline reads those messages and adds versioned analysis outputs.



Human annotations are stored separately or linked by message ID so that predicted labels are not confused with reference labels.



\## Design Principles



\- Keep generation and analysis separate.

\- Keep the raw generated text unchanged; store normalized text separately if preprocessing is applied.

\- Record method names, versions, thresholds, and model metadata.

\- Keep mock data clearly marked and exclude it from research evaluation.

\- Do not use an LLM to silently override conventional NLP predictions.



