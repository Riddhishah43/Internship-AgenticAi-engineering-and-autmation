
# Task 2: Prompt Engineering Experiment

## Objective
Compare three prompt versions for classifying customer support emails.

## Business Task
Classify customer emails based on:
- Category
- Priority
- Sentiment
- Suggested Action

**Test Email:**
"I ordered a laptop last week, but it still hasn't arrived. Please check my order status."

## Version 1: Basic System Prompt

**Approach:** Used basic instructions to classify the customer email.

**Output:**
- Category: Order Status / Shipping Inquiry
- Priority: Medium
- Sentiment: Neutral
- Suggested Action: Check the tracking information and shipping status for the customer's order, then provide a prompt update on the expected delivery date.

## Version 2: Few-Shot Prompting

**Approach:** Added three examples to demonstrate how customer emails should be classified.

**Output:**
- Category: Order Inquiry
- Priority: Medium
- Sentiment: Neutral
- Suggested Action: Check the order tracking status and provide an update to the customer.

## Version 3: Structured JSON Prompt

**Approach:** Used few-shot examples and a JSON response schema to get structured output.

**Output:**
```json
{
    "category": "Order Inquiry",
    "priority": "Medium",
    "sentiment": "Neutral",
    "suggested_action": "Check the shipping and tracking status for the laptop order."
}
```

## Comparison

| Version | Technique | Result |
|---|---|---|
| Version 1 | Basic system prompt | Basic classification |
| Version 2 | Few-shot examples | More guided classification |
| Version 3 | Few-shot + JSON schema | Structured JSON output |

## Conclusion

Version 3 worked best for this experiment because it produced valid, structured JSON with all four required fields. This format is useful for business applications and automation.

## Detailed Report

[View Task 2 Prompt Engineering Report](Task_2_Prompt_Engineering_Report.pdf)