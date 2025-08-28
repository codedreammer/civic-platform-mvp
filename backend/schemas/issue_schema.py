from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional

# ---- Issue Schemas ----
class IssueCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200, description="Issue title")
    description: str = Field(min_length=1, max_length=1000, description="Issue description")

class IssueResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    title: str
    description: str
    # amazonq-ignore-next-line
    likes: int
    is_solved: bool
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

# ---- Comment Schemas ----
class CommentCreate(BaseModel):
    text: str = Field(min_length=1, max_length=500, description="Comment text")

class CommentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    issue_id: int
    text: str
    created_at: Optional[datetime] = None
