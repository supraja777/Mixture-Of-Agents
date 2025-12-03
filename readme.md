# 🧠 Mixture-of-Agents/ Routing Agent (LangGraph + Groq)

This project implements a **Routing / Mixture-of-Agents (MoA) Agent** using **LangGraph** and **Groq (LLaMA 3.3 70B)**.
The agent intelligently decides **which expert LLM persona** should handle a user query:

* 🧮 **Math Expert**
* 💻 **Coding Expert**
* ✍️ **Writing Expert**

Only **one** expert is selected for each query — similar to how real MoE systems activate a subset of experts.

---

## 🚀 How It Works

1. **Router Node**
   The Router LLM reads the user's message and chooses exactly one expert:
   `math`, `coding`, or `writing`.

2. **Expert Node Executes**
   The chosen expert receives the question and generates the final answer.

3. **Graph Ends**
   The output is returned to the user.

---

## 🔁 Flow Overview (Mermaid Diagram)

```mermaid
flowchart TD
    A[User Input] --> B[Router Node<br>Chooses: math / coding / writing]

    B -->|math| C[Math Expert]
    B -->|coding| D[Coding Expert]
    B -->|writing| E[Writing Expert]

    C --> F[END]
    D --> F[END]
    E --> F[END]
```

---

## 📌 Router Logic

The routing LLM follows this system prompt:

```
You are a Router AI.
Look at the last user message.
Choose ONLY ONE expert:
- math
- coding
- writing

Respond with EXACTLY one word: math OR coding OR writing.
```

This ensures deterministic and clean routing.

---

## 🧩 Project Structure

| Component      | Description                                             |
| -------------- | ------------------------------------------------------- |
| `router_node`  | Classifies input → selects expert                       |
| `math_node`    | Handles math questions                                  |
| `coding_node`  | Handles programming questions                           |
| `writing_node` | Handles writing/formatting tasks                        |
| LangGraph      | Controls the agent flow using nodes + conditional edges |

---

## 📘 Example Input

```
Write a python function to reverse a list
```

The router correctly routes this to the **coding expert**.

---

## ✅ Example Output

````
================================== Ai Message ==================================

**Reversing a List in Python**
================================

Here is a simple Python function that reverses a list:

```python
def reverse_list(input_list):
    """
    Reverses the input list.

    Args:
        input_list (list): The list to be reversed.

    Returns:
        list: The reversed list.
    """
    return input_list[::-1]
````

Example Use Case:

```python
my_list = [1, 2, 3, 4, 5]
print(reverse_list(my_list))
```

Output:

```
[5, 4, 3, 2, 1]
```

```

---

## 🛠️ Technologies Used

- **LangGraph** – for building node-based agent workflows  
- **LangChain Core** – message and LLM interaction  
- **Groq LLaMA 3.3 70B** – extremely fast inference  
- **Python 3.10+**

---

