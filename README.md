# Ayurveda Dosha Diagnosis

Explainable causal inference in Ayurveda using knowledge graphs.
A [Streamlit] app that suggests a likely dosha imbalance from symptoms
and explains the reasoning behind the result.

> Research prototype, not a medical tool.

## Demo
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/618c529b-9830-4fb8-b3ba-72f20ab8434e" />

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/2a2fac7e-8af4-4181-a4c5-2e0f243aa47e" />


## How it works
- `knowledge_graph.py` builds a knowledge graph linking symptoms, causes and dosha imbalance
- `diagnosis.py` uses the graph to suggest the likely imbalance and its explanation
- `app.py` is the user interface where you enter [symptoms] and see the result

## Tech used
Python, [graph library], [app framework]

## How to run

Clone or download this repository.

Install the required libraries:

pip install -r requirements.txt

Run the application:

python -m streamlit run app.py

Open the local URL displayed in the terminal.

## Research
Presented at IEEE TQCEBT '26, CHRIST University, Pune.
Paper: [([https://ieeexplore.ieee.org/document/11681546] )]
