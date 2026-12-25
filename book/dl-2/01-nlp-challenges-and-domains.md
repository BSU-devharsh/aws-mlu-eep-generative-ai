---
title: "Chapter 1: Text Data and Natural Language Processing"
---

(bk-dl2-nlp)=
# Chapter 1: Text Data and Natural Language Processing

Module 2 of *Application of Deep Learning to Text and Image Data* turns to text. This chapter explains why text is
hard for a machine, what natural language processing (NLP) covers, how its approaches have changed, and which tools
and AWS services do the work today. The next two chapters turn text into numbers, first by counting words and then
with word embeddings.

## Why it matters

Every generative AI application in this book reads or writes text. The problems this chapter lists, such as
ambiguity, idioms, sarcasm, and domain vocabulary, are the same problems a foundation model on Amazon Bedrock has to
handle, and the reason simple keyword rules fail on real user input. Knowing them helps you design tests, choose
between a managed NLP service and a foundation model, and explain why a model misread a sentence.

## Why text is hard

Text is **unstructured**: it has no fixed columns, and one review can mention a date, a product, a person, and an
opinion in any order. It is also ambiguous at every level. A word such as *bank* has several meanings
(**polysemy**), *there*, *their*, and *they're* sound alike (homophones), and *Washington* can be a person, a city,
or a state (**named entities**). Whole phrases can mislead too:

- **Idioms** do not mean their words. *Kick the bucket* is not about a bucket.
- **Sarcasm and irony** say the opposite of what they mean, often with cues that only the tone of voice carries.
- **Negation** flips a word's meaning: *not bad* is mildly positive.
- **Colloquialisms, slang, and regional variation**: *I'm gonna bounce* means *I am leaving*, and *sick* can be
  praise.

Real text adds noise: acronyms such as *IP* (intellectual property or internet protocol), new words such as
*unfriend*, stretched spellings such as *sooooo loooong*, HTML tags, emojis, dates and phone numbers in many formats,
and clitics such as *I'm*. Specialized fields bring their own **domain vocabulary**, such as *myocardial infarction*
in cardiology or *amicus curiae* in law. Data can also be **noisy** (typos), **incomplete** (missing fields), or
**inconsistent** (conflicting sources), and there is a great deal of it: labeling text by hand is slow and costly.

Linguists describe these problems at five **levels of linguistic knowledge**: phonetics and phonology (sounds),
morphology (how words form from smaller units called morphemes), syntax (how words combine into sentences),
semantics (meaning), and pragmatics (meaning in context). A system can fail at any of them.

## What NLP covers

A **natural language** is a human language that evolved through use, such as English, Arabic, Mandarin, Spanish, or
Hindi. Constructed languages such as Esperanto and Klingon, animal communication, and programming languages are not.
**Natural language processing (NLP)** is the branch of AI that lets machines understand, interpret, and generate
natural language. It has two subfields: **natural language understanding (NLU)** extracts meaning, intent, and
entities from text, and **natural language generation (NLG)** produces fluent text.

Common NLP tasks include:

- **Sentiment analysis**: the opinion or emotional tone of reviews, posts, or patient feedback.
- **Named entity recognition (NER)**: people, organizations, places, drugs, or products in text.
- **Machine translation**: text from one language into another, keeping its meaning.
- **Text classification and summarization**: sorting documents and shortening them.
- **Question answering, chatbots, and information extraction**: answering users and pulling facts out of documents
  such as contracts.

These tasks appear in every domain: clinical notes in healthcare, market news in finance, contract review in law,
and support tickets in customer service.

## Three approaches, and the tools for each

NLP has moved through three approaches. **Rule-based** systems apply hand-written rules, such as a list of patterns
for company names; they are transparent but brittle. **Statistical** systems learn patterns from labeled data with
models such as naive Bayes or logistic regression over word counts, the method of the next chapter. **Deep learning**
systems learn their own features: word embeddings (Chapter 3), then recurrent networks, and now transformers, which
pretrain on large corpora and are fine-tuned or prompted for each task.

The course lists the common open source tools. NLTK offers tokenization, stemming, tagging, and parsing; spaCy offers
fast pretrained pipelines for part-of-speech tagging, NER, and dependency parsing; Gensim offers topic models and word
embeddings; and Hugging Face Transformers offers pretrained transformer models. Two of the course's names have
changed since the slides were written. *PyTorch-Transformers* is the old name of Hugging Face Transformers, renamed in
its version 2.0 release in 2019 when it added TensorFlow 2.0 support
([release notes](https://zenodo.org/record/3462038)). GluonNLP is built on Apache MXNet, which the Apache Software
Foundation retired in September 2023 and moved to the Apache Attic, so it no longer receives updates
([Apache Attic](https://attic.apache.org/projects/mxnet.html)).

On AWS, **Amazon Comprehend** offers managed NLP: entities, key phrases, sentiment, language detection, PII
detection, and custom classifiers. Three of its features, topic modeling, event detection, and prompt safety
classification, stopped accepting new customers on April 30, 2026, and AWS points those users to Amazon Bedrock
models and Amazon Bedrock Guardrails instead
([Amazon Comprehend feature availability change](https://docs.aws.amazon.com/comprehend/latest/dg/comprehend-availability-change.html)).
The rest of Comprehend is unaffected. **Amazon Translate** handles machine translation, and Amazon Bedrock's
foundation models handle tasks that need open-ended understanding or generation.

{ref}`Figure DL2.1 <fig-bk-dl2-nlp>` sums up the chapter in six steps. Steps 1 to 3 are the challenges, step 4 is
what NLP does, step 5 is how its approaches changed, and step 6 is where AWS fits.

```{figure} ../_static/figures/bk_dl2_nlp.*
:name: fig-bk-dl2-nlp
:alt: Six numbered cards. Step 1, text is unstructured and ambiguous, one sentence can have several meanings, idioms do not mean their words, and sarcasm says the opposite. Step 2, a word-list sentiment scorer gets one of six test sentences right, failing on negation, an idiom, sarcasm, slang, and the medical phrase tested positive. Step 3, other challenges are data volume, domain vocabulary, and noisy text, at every linguistic level from sounds and word forms to syntax, meaning, and context. Step 4, NLP covers understanding, NLU, and generation, NLG, such as sentiment, entities, translation, classification, summaries, questions, and extraction. Step 5, approaches moved from hand-written rules to statistical machine learning to deep learning. Step 6, on AWS, Amazon Comprehend and Amazon Translate offer ready-made NLP, and Amazon Bedrock offers foundation models for the rest.
:width: 95%
:align: center
:class: anim-fig

Figure DL2.1: Natural language processing: why text is hard, and what NLP does with it
```

The snippet below is a rule-based sentiment scorer: it adds one for each positive word and subtracts one for each
negative word. It runs on six sentences, each with a different challenge, and makes no AWS calls.

```python
# Why text is hard: a word-list sentiment scorer that counts positive and negative words,
# tried on sentences with negation, an idiom, sarcasm, and domain vocabulary. No AWS calls.
POSITIVE = {"good", "great", "love", "excellent", "fast", "helpful", "positive"}
NEGATIVE = {"bad", "terrible", "hate", "slow", "broken", "sick"}

def score(text):
    words = text.lower().replace(".", "").replace("!", "").replace(";", "").split()
    return sum(w in POSITIVE for w in words) - sum(w in NEGATIVE for w in words)

cases = [("The support team was helpful and fast.", "positive", "plain"),
         ("The battery is not bad at all.", "positive", "negation"),
         ("This update broke the ice with my team.", "positive", "idiom"),
         ("Great, it crashed again. I love waiting.", "negative", "sarcasm"),
         ("The new skateboard trick is sick!", "positive", "slang"),
         ("Patient tested positive; no adverse events.", "neutral", "domain terms")]
for text, truth, kind in cases:
    s = score(text)
    guess = "positive" if s > 0 else "negative" if s < 0 else "neutral"
    print(f"{kind:13s} score {s:+d} -> {guess:8s} (truth {truth:8s}) {'ok' if guess == truth else 'WRONG'}")
```

```text
plain         score +2 -> positive (truth positive) ok
negation      score -1 -> negative (truth positive) WRONG
idiom         score +0 -> neutral  (truth positive) WRONG
sarcasm       score +1 -> positive (truth negative) WRONG
slang         score -1 -> negative (truth positive) WRONG
domain terms  score +1 -> positive (truth neutral ) WRONG
```

The scorer gets only the plain sentence right. It reads *not bad* as negative, misses the idiom, takes the sarcastic
*great* and *love* at face value, reads the slang *sick* as negative, and counts the medical *positive*, a test
result, as praise. Each failure is a word read without its context. Statistical models learn some context from data,
and the embeddings, recurrent networks, and transformers of the coming chapters learn much more.

### Check your understanding: why a word list fails

Try this question before you open the answer. A sentiment scorer counts words from a positive list and a negative
list. It rates the clinical note *Patient tested positive; no adverse events.* as positive. What explains the mistake?

- **A.** The word *adverse* is on the negative list, and the word *no* reverses its score
- **B.** The word *positive* reports a test result here, and the list treats it as praise
- **C.** The semicolon joins two clauses, and the scorer reads only the first of them
- **D.** The sentence has only seven words, and short texts score high by default

```{admonition} Answer
:class: dropdown
**B.** Domain vocabulary changes meaning: *positive* is praise in a review and a finding in a medical record. A word
counter has no rule for negation, it ignores punctuation, and length does not matter to a count of listed words.
```

### Check your understanding: NLU and NLG

Try this question before you open the answer. Which task is natural language generation rather than understanding?

- **A.** Finding the names of drugs in a set of clinical notes
- **B.** Labeling a product review as positive or negative
- **C.** Writing a one-paragraph summary of a support ticket
- **D.** Detecting which language a customer message is in

```{admonition} Answer
:class: dropdown
**C.** A summary is new text that the system writes, which is generation. Entity recognition, sentiment analysis, and
language detection extract information from existing text, which is understanding.
```

## Key takeaways

The points below summarize what makes text hard and what NLP does.

- Text is **unstructured** and ambiguous: polysemy, named entities, **idioms**, **sarcasm**, negation, slang, and
  domain vocabulary all change meaning with context.
- Problems arise at every **linguistic level**, from sounds and word forms to syntax, meaning, and context.
- **NLP** covers understanding (**NLU**: sentiment, entities, classification) and generation (**NLG**: summaries,
  translation, answers).
- Approaches moved from **rules** to **statistical** models to **deep learning**; a word-list scorer gets one of six
  test sentences right.
- PyTorch-Transformers is now Hugging Face Transformers, GluonNLP's MXNet base was retired in 2023, and three Amazon
  Comprehend features closed to new customers on April 30, 2026, with Amazon Bedrock as the suggested path.
