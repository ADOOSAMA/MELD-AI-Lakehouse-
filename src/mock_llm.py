import random
from typing import List, Dict, Any


class MockLLMService:

    def __init__(self):
        self.mock_responses = {
            "intent_classification": {
                "Show average MELD score": "data_query",
                "How is MELD score trending": "trend_analysis",
                "Find high-risk patients": "patient_search",
                "Calculate MELD score": "meld_score",
                "Which patients have highest risk": "risk_assessment"
            },
            "dax_generation": {
                "Show average MELD score": "AVERAGE(meld_scores[meld_score])",
                "How is MELD score trending": "CALCULATE(AVERAGE(meld_scores[meld_score]), DATESINPERIOD(meld_scores[charttime], TODAY(), -30, DAY))",
                "Find high-risk patients": "CALCULATE(COUNTROWS(meld_scores), meld_scores[risk_category] = \"High\")",
                "Calculate MELD score": "COUNTROWS(meld_scores)",
                "Which patients have highest risk": "CALCULATE(COUNTROWS(meld_scores), meld_scores[risk_category] = \"Critical\")"
            },
            "explanations": {
                "Show average MELD score": "This query shows the average MELD score for all patients. MELD score is an important indicator for assessing the prognosis of liver disease patients, with normal range typically between 6-40.",
                "How is MELD score trending": "This query analyzes the trend of MELD score changes over the past 30 days, helping to understand the direction of patient condition development.",
                "Find high-risk patients": "This query counts the total number of high-risk patients, where high risk typically refers to patients with MELD score over 25.",
                "Calculate MELD score": "This query calculates the total number of MELD scores, which are calculated based on bilirubin, INR and creatinine values.",
                "Which patients have highest risk": "This query counts the number of critical patients (highest MELD scores), who need priority attention."
            }
        }

        self.suggestions_map = {
            "data_query": [
                "Show me the average MELD score",
                "How many high-risk patients do we have?",
                "What is the total number of patients?",
                "Display the current ICU capacity"
            ],
            "trend_analysis": [
                "How is the MELD score trending?",
                "Show me the 30-day trend",
                "Compare this month to last month",
                "What is the risk trend over time?"
            ],
            "patient_search": [
                "Find patients with MELD score above 25",
                "Show me critical risk patients",
                "List patients admitted this week",
                "Find patients by risk category"
            ],
            "meld_score": [
                "Calculate the current MELD score",
                "What factors affect MELD score?",
                "Show MELD score distribution",
                "Compare MELD scores by category"
            ],
            "risk_assessment": [
                "Which patients are highest risk?",
                "Show risk stratification",
                "How many patients are improving?",
                "What is the risk trend?"
            ]
        }

    def classify_intent(self, query: str) -> str:
        query_lower = query.lower()

        if any(word in query_lower for word in ["average", "mean"]):
            return "data_query"
        elif any(word in query_lower for word in ["trend", "change"]):
            return "trend_analysis"
        elif any(word in query_lower for word in ["find", "search"]):
            return "patient_search"
        elif any(word in query_lower for word in ["calculate", "meld"]):
            return "meld_score"
        elif any(word in query_lower for word in ["risk", "highest"]):
            return "risk_assessment"
        else:
            return "data_query"

    def generate_dax(self, query: str, intent: str) -> str:
        query_lower = query.lower()

        if "average" in query_lower:
            if "meld" in query_lower:
                return "AVERAGE(meld_scores[meld_score])"
            else:
                return "AVERAGE(meld_scores[meld_score])"
        elif "count" in query_lower:
            if "patient" in query_lower:
                return "COUNTROWS(patients)"
            else:
                return "COUNTROWS(meld_scores)"
        elif "high risk" in query_lower:
            return "CALCULATE(COUNTROWS(meld_scores), meld_scores[risk_category] = \"High\")"
        elif "trend" in query_lower:
            return "CALCULATE(AVERAGE(meld_scores[meld_score]), DATESINPERIOD(meld_scores[charttime], TODAY(), -30, DAY))"
        else:
            return "COUNTROWS(meld_scores)"

    def _generate_mock_data(self, dax_query: str) -> Dict[str, Any]:
        if "AVERAGE" in dax_query:
            return {
                "data": [
                    {"value": 18.5, "category": "Average MELD Score"},
                    {"value": 22.3, "category": "Average Bilirubin"},
                    {"value": 1.8, "category": "Average INR"}
                ],
                "execution_time": "0.05s"
            }
        elif "COUNTROWS" in dax_query and "High" not in dax_query:
            return {
                "data": [
                    {"value": 150, "category": "Total Patients"},
                    {"value": 89, "category": "Total MELD Records"},
                    {"value": 45, "category": "Total Lab Results"}
                ],
                "execution_time": "0.03s"
            }
        elif "CALCULATE" in dax_query or "High" in dax_query:
            return {
                "data": [
                    {"value": 25, "category": "High Risk Patients"},
                    {"value": 12, "category": "Critical Risk Patients"},
                    {"value": 38, "category": "Medium Risk Patients"}
                ],
                "execution_time": "0.04s"
            }
        else:
            return {
                "data": [
                    {"value": 150, "category": "Total Records"},
                    {"value": 18.5, "category": "Average Score"},
                    {"value": 25, "category": "High Risk Count"}
                ],
                "execution_time": "0.05s"
            }

    def generate_explanation(self, query: str, dax_query: str, result: Dict[str, Any]) -> str:
        query_lower = query.lower()

        if "average" in query_lower:
            return "This query calculates the average MELD score for all patients. MELD score is an important indicator for assessing the prognosis of liver disease patients, with normal range typically between 6-40."
        elif "count" in query_lower:
            return "This query counts the total number of patients, helping to understand ICU capacity and patient scale."
        elif "high risk" in query_lower:
            return "This query counts the number of high-risk patients, who typically require closer monitoring and more aggressive treatment."
        elif "trend" in query_lower:
            return "This query analyzes the temporal trend of MELD scores, helping to understand the pattern of patient condition changes."
        else:
            return "This query provides an overview of medical data, helping the medical team understand the current patient status."

    def process_query(self, query: str) -> Dict[str, Any]:
        try:
            intent = self.classify_intent(query)
            dax_query = self.generate_dax(query, intent)
            mock_data = self._generate_mock_data(dax_query)
            explanation = self.generate_explanation(query, dax_query, mock_data)

            return {
                "success": True,
                "query": query,
                "intent": intent,
                "dax_query": dax_query,
                "result": mock_data.get("data", []),
                "explanation": explanation,
                "execution_time": mock_data.get("execution_time", "0.05s")
            }
        except Exception as e:
            return {
                "success": False,
                "query": query,
                "intent": "unknown",
                "dax_query": "",
                "result": [],
                "explanation": "",
                "execution_time": "0.00s",
                "error": str(e)
            }

    def get_mock_result(self, query: str) -> Dict[str, Any]:
        return self.process_query(query)

    def get_query_suggestions(self, intent: str) -> List[str]:
        # Normalize intent name: support both display names and internal names
        intent_lower = intent.lower().replace(" ", "_")
        return self.suggestions_map.get(intent_lower, self.suggestions_map.get("data_query", []))
