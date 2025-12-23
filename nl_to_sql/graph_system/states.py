from typing import TypedDict, List, Dict, Union, Optional
from nl_to_sql.utils import ClarificationNeeded, SQLOutput

QueryAnalysisResult = Union[ClarificationNeeded, SQLOutput]

class AgentState(TypedDict):

    natural_language_query: str
    conversation_history: List[Dict[str, str]]
    result: Optional[QueryAnalysisResult]
    table_schema: str
    table_columns_description: Dict[str, Dict[str, str]]
    error: Optional[str]
    needs_clarification: bool
    csv_result: Optional[str]