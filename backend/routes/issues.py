from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from sqlalchemy import text
from database import get_db
from models import Issue, Comment
from schemas.issue_schema import IssueCreate, IssueResponse, CommentCreate, CommentResponse
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

# Create a new issue
# amazonq-ignore-next-line
@router.post("/", response_model=IssueResponse)
def create_issue(payload: IssueCreate, db: Session = Depends(get_db)):
    if not payload.title.strip():
        raise HTTPException(status_code=400, detail="Title cannot be empty")
    if not payload.description.strip():
        raise HTTPException(status_code=400, detail="Description cannot be empty")
    
    try:
        # amazonq-ignore-next-line
        new_issue = Issue(title=payload.title.strip(), description=payload.description.strip())
        db.add(new_issue)
        db.commit()
        db.refresh(new_issue)
        return new_issue
    except IntegrityError as e:
        db.rollback()
        logger.error(f"Database integrity error: {e}")
        raise HTTPException(status_code=400, detail="Invalid data provided")
    except SQLAlchemyError as e:
        # amazonq-ignore-next-line
        db.rollback()
        logger.error(f"Database error: {e}")
        raise HTTPException(status_code=500, detail="Database operation failed")
    except Exception as e:
        db.rollback()
        logger.error(f"Unexpected error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

# Get all issues
@router.get("/", response_model=list[IssueResponse])
def list_issues(db: Session = Depends(get_db)):
    return db.query(Issue).all()

# Like an issue (atomic operation)
@router.post("/{issue_id}/like", response_model=IssueResponse)
def like_issue(issue_id: int, db: Session = Depends(get_db)):
    if issue_id <= 0:
        raise HTTPException(status_code=400, detail="Invalid issue ID")
    
    try:
        # Atomic increment to prevent race conditions
        result = db.execute(
            text("UPDATE issues SET likes = likes + 1 WHERE id = :issue_id"),
            {"issue_id": issue_id}
        )
        
        if result.rowcount == 0:
            raise HTTPException(status_code=404, detail="Issue not found")
        
        db.commit()
        
        # Fetch updated issue
        issue = db.query(Issue).filter(Issue.id == issue_id).first()
        # amazonq-ignore-next-line
        return issue
        
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"Database error while liking issue {issue_id}: {e}")
        raise HTTPException(status_code=500, detail="Failed to like issue")
    except Exception as e:
        db.rollback()
        logger.error(f"Unexpected error while liking issue {issue_id}: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

# Comment on an issue
@router.post("/{issue_id}/comments", response_model=CommentResponse)
def add_comment(issue_id: int, payload: CommentCreate, db: Session = Depends(get_db)):
    if issue_id <= 0:
        raise HTTPException(status_code=400, detail="Invalid issue ID")
    if not payload.text.strip():
        raise HTTPException(status_code=400, detail="Comment cannot be empty")
    
    try:
        # Check if issue exists
        issue = db.query(Issue).filter(Issue.id == issue_id).first()
        if not issue:
            raise HTTPException(status_code=404, detail="Issue not found")
        
        new_comment = Comment(issue_id=issue.id, text=payload.text.strip())
        db.add(new_comment)
        db.commit()
        db.refresh(new_comment)
        return new_comment
        
    except HTTPException:
        raise
    except IntegrityError as e:
        db.rollback()
        logger.error(f"Database integrity error: {e}")
        raise HTTPException(status_code=400, detail="Invalid comment data")
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"Database error: {e}")
        raise HTTPException(status_code=500, detail="Failed to add comment")
    except Exception as e:
        db.rollback()
        logger.error(f"Unexpected error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

# Mark issue as solved
@router.put("/{issue_id}/solve", response_model=IssueResponse)
def solve_issue(issue_id: int, db: Session = Depends(get_db)):
    if issue_id <= 0:
        raise HTTPException(status_code=400, detail="Invalid issue ID")
    
    try:
        issue = db.query(Issue).filter(Issue.id == issue_id).first()
        if not issue:
            raise HTTPException(status_code=404, detail="Issue not found")
        if issue.is_solved:
            raise HTTPException(status_code=400, detail="Issue already solved")
        
        issue.is_solved = True
        db.commit()
        db.refresh(issue)
        return issue
        
    except HTTPException:
        raise
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"Database error: {e}")
        raise HTTPException(status_code=500, detail="Failed to mark issue as solved")
    except Exception as e:
        db.rollback()
        logger.error(f"Unexpected error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")
