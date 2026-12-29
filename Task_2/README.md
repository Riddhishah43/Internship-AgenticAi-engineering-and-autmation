# Task 2: Prompt Engineering Experiment

# Objective
Compare three prompt versions to improve the classification of customer support emails.

# Business Task
Classify customer emails based on:
- Category
- Priority
- Sentiment
- Suggested Action

# Test Dataset
Tested all three prompt versions using **5 different customer emails**, covering:
- Order status inquiry
- Refund request
- Angry product complaint
- General product inquiry
- Positive customer feedback

# Prompt Versions

### Version 1: Basic System Prompt
- Used basic instructions to classify customer emails.
- Produced plain-text output.
- Categories were not consistently aligned with the allowed category list.

### Version 2: Few-Shot Prompting
- Added examples to guide the classification.
- Used a fixed list of categories, priorities, and sentiments.
- Improved classification consistency.

### Version 3: Structured JSON Prompt
- Used few-shot examples and a JSON response schema.
- Produced structured JSON output with all four required fields.
- Successfully parsed the JSON output for all 5 test emails.

# Comparison

| Criteria | Version 1 | Version 2 | Version 3 |
|---|---|---|---|
| Emails tested | 5 | 5 | 5 |
| Category matches | 0/5 | 5/5 | 5/5 |
| Valid priority | 5/5 | 5/5 | 5/5 |
| Valid sentiment | 5/5 | 5/5 | 5/5 |
| JSON parsing | N/A | N/A | 5/5 |

# Shared Setup
Created `gemini_setup.py` to manage Gemini client initialization and API key loading. All three versions use this shared setup.

# Screenshots
Screenshots of all three prompt versions are available in the `screenshots` folder.

# Conclusion
Version 3 performed best because it produced consistent, structured JSON output that could be parsed and reused in business applications and automation.

# Detailed Report
[View Task 2 Prompt Engineering Report](Task_2_Prompt_Engineering_Report.pdf)