

\# ClassVerse Methodology



\## 1. Research Design



ClassVerse uses a small-scale, controlled experimental design. Four LLM-powered student personas generate bounded conversations in Romanized Bangla-English. Conventional NLP components then analyze the generated messages. Human annotations provide reference labels for evaluating the analysis outputs.



The project separates three functions:



1\. \*\*Conversation Generation:\*\* LLM agents generate student dialogue.

2\. \*\*Message Analysis:\*\* Conventional NLP methods analyze the dialogue.

3\. \*\*Evaluation:\*\* Human annotators label selected messages and compare those labels with automated predictions.



The analysis components are software modules, not additional LLM-powered conversational agents.



\## 2. Conversation Generation



The user selects a topic, for example exam stress, assignments, friendships, campus life, or student events.



Four student personas take turns in a fixed order:



\- Rafi — studious and practical.

\- Mira — friendly and supportive.

\- Sami — humorous and casual.

\- Nila — creative and solution-oriented.



Each agent receives the selected topic, its persona instructions, the language instructions, and the conversation history available before its turn.



The initial prototype uses two rounds (eight messages), with the option to vary the number of rounds in later experiments.



The target output is natural, informal Romanized Bangla-English. Bangla is written using the Roman alphabet, and the agents should mix Bangla and English naturally rather than mechanically translating sentences.



Generated messages and metadata are stored as structured JSON.



\## 3. NLP Analysis Components



The prototype contains four supporting analysis components:



\- \*\*Language Analyst:\*\* Identifies whether a message appears Bangla, English, or mixed. This supports characterization of the data and is not one of the three primary research tasks in the initial evaluation.



\- \*\*Sentiment Analyst:\*\* Assigns a sentiment label (positive, negative, neutral, or mixed, subject to the final annotation guideline) using conventional NLP methods.



\- \*\*Topic Analyst:\*\* Predicts whether a message is relevant to the user-selected topic. Topic and keyword extraction may be used as supporting evidence, but keyword overlap alone should not be treated as proof of relevance.



\- \*\*Repetition Analyst:\*\* Detects exact repetition and semantic similarity between a message and earlier messages in the same conversation.



A Python-based Decision component combines and formats the outputs for the dashboard. It does not need to be an LLM agent and should not invent a label unsupported by the underlying analysis.



\## 4. Human Annotation



A sample of generated messages will be independently annotated by both group members.



The annotation guide will define:



\- Sentiment categories and how to handle mixed or context-dependent sentiment.

\- Topic relevance as relevant or irrelevant to the selected topic.

\- Repetition as none, exact repetition, or semantic repetition, with the comparison context specified.



Annotators should label messages using the available conversation context, not just isolated keywords.



Disagreements will be reviewed and resolved through discussion to create an adjudicated reference set. Where appropriate, inter-annotator agreement will be reported before adjudication.



\## 5. Evaluation



Automated predictions will be compared with the adjudicated human labels.



The evaluation will report:



\- Precision, recall, and F1-score per class.

\- Macro-F1 where class imbalance is relevant.

\- Confusion matrices to inspect common errors.



Accuracy may be included but should not be the only metric.



For repetition detection, the unit of evaluation must be clearly defined. For example, whether a message contains any repetition relative to earlier messages, and whether that repetition is exact or semantic.



Avoid treating every pairwise comparison as an independent message-level example unless the evaluation design explicitly accounts for that.



\## 6. Data Management and Reproducibility



Each conversation record should preserve:



\- Conversation and experiment identifiers.

\- Topic, language condition, script, and generation configuration.

\- Model provider, model identifier, prompt version, and generation timestamp when available.

\- Agent identities and turn order.

\- Message identifiers, speakers, rounds, turns, and text.

\- Automated analysis outputs and method/version metadata.

\- Human annotations and adjudication status, stored separately or linked by stable message identifiers.



Mock responses are for software testing only. They must be marked as mock data and excluded from the research evaluation dataset.



API-generated conversations should be recorded with the actual model and prompt metadata.



\## 7. Limitations



The initial dataset is small and generated by an LLM, so it may not represent the diversity of natural student conversations.



Romanized Bangla spelling is inconsistent, code-mixing varies, and conventional NLP tools may have limited support for this form of language.



Results should therefore be interpreted as an evaluation on the collected generated dataset, with limitations and failure examples reported transparently.



