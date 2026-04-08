# 🚀 WorkSim Environment

### Team: **TechVitals**

**Team Members:** Ishaan Sharma, Siddhita Seth Madan, Mehak

---

## 🧠 Overview

**WorkSim Environment** is a real-world AI evaluation environment built for the Meta AI x Hugging Face OpenEnv Hackathon.

It simulates practical tasks that AI agents commonly perform in real-world workflows, such as:

* 📧 Email classification
* 💻 Code review
* 📊 Data cleaning

The goal is to provide a structured environment where an AI agent can:

1. Observe a task
2. Take an action
3. Receive a reward (score)

---

## ⚙️ Environment Design

### 🔹 Observation Space

Each task provides structured input in the form:

```json
{
  "task": "<task_type>",
  "input": { ... }
}
```

---

### 🔹 Action Space

The agent responds with:

```json
{
  "output": "<agent_response>"
}
```

---

### 🔹 Reward System

* Score range: **0.0 to 1.0**
* Partial rewards supported
* Deterministic evaluation

---

## 🧩 Tasks

### 🟢 1. Email Classification (Easy)

Classify an email into categories like:

* spam
* normal

**Objective:** Identify malicious or irrelevant emails.

---

### 🟡 2. Code Review (Medium)

Analyze a code snippet and:

* Detect bugs
* Suggest improvements

**Example Issue:** Division by zero

---

### 🔴 3. Data Cleaning (Hard)

Convert messy/unstructured data into clean, structured format.

**Example Challenge:**

* Convert text-based numbers into integers
* Standardize inconsistent data

---

## 🎯 Reward Mechanism

Each task evaluates the agent’s output and returns:

* **1.0** → Fully correct
* **0.5** → Partially correct
* **0.0** → Incorrect

Grading logic is implemented directly inside each task for simplicity and reproducibility.

---

## 🤖 Baseline Evaluation

A baseline script (`baseline_inference.py`) is included to evaluate model performance using the OpenAI API.

It:

* Runs all tasks
* Collects rewards
* Outputs an average score

---

## 🐳 Running the Project

### Build Docker Image

```bash
docker build -t worksim .
```

### Run Container

```bash
docker run worksim
```

---

## 📁 Project Structure

```
worksim-env/
│
├── env.py
├── schemas.py
├── openenv.yaml
├── baseline_inference.py
├── Dockerfile
├── requirements.txt
│
├── tasks/
├── graders/
```

---

## 🏆 Hackathon Context

This project is built as part of the **Meta AI x Hugging Face OpenEnv Hackathon**, which focuses on:

* Building standardized environments for AI agents
* Evaluating real-world capabilities
* Enabling reproducible benchmarking

WorkSim aligns with these goals by providing:

* Real-world task simulation
* Deterministic evaluation
* Structured environment design

---

## 🚀 Future Improvements

* Multi-step task interaction
* Memory-based agent behavior
* Expanded dataset complexity
* Additional real-world scenarios

---

## 📌 Conclusion

WorkSim Environment demonstrates how AI agents can be evaluated in structured, real-world scenarios using OpenEnv principles.

It provides a simple yet extensible framework for benchmarking AI capabilities across multiple domains.

---
