from pydantic import BaseModel, Field, field_validator
from typing import Literal

class FollowUpQuestion(BaseModel):
    """Modèle pour une question de clarification"""
    question: str = Field(description="La question à poser à l'utilisateur")
    reason: str = Field(description="Pourquoi cette question est nécessaire")
    suggestions: list[str] = Field(
        description="Suggestions de réponses possibles",
        default=[]
    )

class ClarificationNeeded(BaseModel):
    """Modèle quand l'agent a besoin de clarifications"""
    needs_clarification: Literal[True] = Field(description="Indique qu'une clarification est nécessaire")
    issues: list[str] = Field(description="Liste des problèmes identifiés dans la requête")
    follow_up_questions: list[FollowUpQuestion] = Field(
        description="Questions à poser pour clarifier"
    )
    partial_understanding: str = Field(
        description="Ce que l'agent a compris jusqu'à présent"
    )

class SQLOutput(BaseModel):
    needs_clarification: Literal[False] = Field(description="Pas besoin de clarification")
    sql_query: str = Field(description="La requête SQL générée")
    query_type: Literal["SELECT", "INSERT", "UPDATE", "DELETE", "CREATE", "DROP"]
    tables_used: list[str]
    explanation: str
    confidence: float = Field(..., ge=0.0, le=1.0)
    assumptions: list[str] = Field(default_factory=list)

    @field_validator('sql_query')
    @classmethod
    def sql_must_not_be_empty(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError('La requête SQL ne peut pas être vide')
        return v.strip()