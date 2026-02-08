# Personalised Trading Education

## Tech Stack Strategy
**Programming Language:** Python

**Core Frameworks & Libraries:**
*   **UI/Frontend:** `Streamlit` (for rapid live demo creation)
*   **LLM Orchestration:** `LangChain` (for chaining prompts and retrieving context)
*   **API Integration:** `DeepSeek API Platform` (direct API access with high-quality reasoning)

**AI Models (via DeepSeek API):**
*   **Primary Model:** `deepseek-chat` (cost-effective, excellent reasoning capabilities)
*   **Alternative:** `deepseek-reasoner` (advanced reasoning for complex analysis)

**Data Processing:**
*   **Data Analysis:** `Pandas` (to process user trade logs/CSVs for the "break down past trades" feature)
*   **Visualization:** `Plotly` (to visualize entry/exit points on charts)

---

### The Challenge
*How might we use Generative AI to provide personalised trading education and strategy explanations tailored to each trader's level and interests?*

### The Problem
Trading education is usually one-size-fits-all. Beginners get overwhelmed by advanced content, while experienced traders waste time on the basics. Nobody gets explanations that match how they actually trade.

**Trader Feedback:**
> "I watched 20 YouTube videos on technical analysis. Half were too basic, half were too advanced. None matched what I actually trade."

> "I lost money on a trade and still don't understand what went wrong. I wish someone would explain it using my actual trade."

> "Every trading course assumes I want to trade forex. I trade synthetics. The examples never apply to me."

> "I learn better with examples than theory. But all the educational content is theoretical."

The core issue is that trading education treats all learners the same. Real learning happens when content adapts to the learner's context, level, and learning style.

### Why This Matters Now
Educated traders make better decisions, have better outcomes, and stay longer. While creating personalised educational content at scale was previously impossible, Generative AI now allows for the creation of customised explanations, relevant examples, and adapted teaching styles based on the individual learner.

### The Opportunity
Build an AI-powered education system that:
*   Assesses what the trader already knows and what they need to learn.
*   Explains concepts using examples from products they actually trade.
*   Breaks down their own past trades to teach lessons.
*   Adapts explanation style to how they learn best.
*   Creates a personalised curriculum based on their goals.

### Constraints

| Constraint | Rationale |
| :--- | :--- |
| **Must demo live** | No slide decks. Show us working software. |
| **AI must add value** | This is an AI hackathon. GenAI must be core to your solution. |
| **Educational focus** | Content teaches concepts and analysis, not "how to win." No promises of profits. |

### Evaluation Criteria

| Criterion | Weight | What We're Looking For |
| :--- | :--- | :--- |
| **Insight** | 30% | Does your solution understand how people actually learn to trade? |
| **Usefulness** | 25% | Would a trader choose this over generic YouTube tutorials? |
| **Craft** | 20% | Is the UX considered? Is the AI integration thoughtful? |
| **Ambition** | 15% | Did you take a risk? Try something unexpected? |
| **Demo** | 10% | Can you tell the story of what you built and why it matters? |

### Questions Worth Considering
*   What's the difference between information and education?
*   How do you know if someone actually learned something?
*   Can AI explain a trader's own losing trade without making them defensive?
*   What makes a trading example memorable vs. forgettable?
*   How do you keep education engaging, not boring?

### What Would Blow Our Minds
*   An AI tutor that explains my trades better than I understand them myself.
*   Something that creates a curriculum specifically for how I trade.
*   Education that uses my own wins and losses as teaching moments.
*   Something that makes learning to trade actually fun.
