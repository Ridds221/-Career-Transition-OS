from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Optional, List

router = APIRouter(prefix="/career", tags=["career"])

# Career database
CAREERS = {
    "teacher": {
        "title": "Teacher",
        "skills": {
            "communication": 9,
            "public_speaking": 9,
            "curriculum_design": 8,
            "classroom_management": 9,
            "lesson_planning": 8,
            "assessment_design": 7,
            "empathy": 9,
            "conflict_resolution": 8,
            "time_management": 7
        },
        "salary_range": [45000, 75000],
        "typical_roles": ["High School Teacher", "Elementary Teacher", "Special Ed Teacher"]
    },
    "instructional_designer": {
        "title": "Instructional Designer",
        "skills": {
            "curriculum_design": 9,
            "assessment_design": 8,
            "authoring_tools": 8,
            "learning_theories": 8,
            "storyboarding": 7,
            "communication": 8,
            "project_management": 7,
            "basic_html_css": 5,
            "stakeholder_management": 7
        },
        "salary_range": [65000, 95000],
        "typical_roles": ["Instructional Designer", "Learning Experience Designer", "eLearning Developer"]
    },
    "project_manager": {
        "title": "Project Manager",
        "skills": {
            "project_management": 9,
            "agile": 8,
            "jira": 7,
            "stakeholder_management": 8,
            "risk_management": 8,
            "budgeting": 7,
            "communication": 8,
            "leadership": 8,
            "time_management": 8
        },
        "salary_range": [70000, 110000],
        "typical_roles": ["Project Manager", "Program Manager", "Scrum Master"]
    },
    "ux_designer": {
        "title": "UX Designer",
        "skills": {
            "user_research": 8,
            "wireframing": 9,
            "prototyping": 9,
            "figma": 9,
            "visual_design": 8,
            "information_architecture": 8,
            "usability_testing": 8,
            "design_thinking": 8,
            "communication": 7,
            "basic_html_css": 5
        },
        "salary_range": [65000, 105000],
        "typical_roles": ["UX Designer", "UI Designer", "Product Designer"]
    },
    "data_analyst": {
        "title": "Data Analyst",
        "skills": {
            "sql": 8,
            "python": 7,
            "excel": 8,
            "data_visualization": 7,
            "statistics": 7,
            "communication": 7,
            "problem_solving": 8,
            "critical_thinking": 8,
            "tableau": 6
        },
        "salary_range": [60000, 95000],
        "typical_roles": ["Data Analyst", "Business Intelligence Analyst", "Data Analyst"]
    }
}

class UserSkillsInput(BaseModel):
    skills: Dict[str, int]
    current_job: Optional[str] = None
    target_job: Optional[str] = None

class CareerSuggestion(BaseModel):
    career: str
    title: str
    match_score: float
    gap_count: int
    estimated_months: int
    salary_range: List[int]
    typical_roles: List[str]

@router.get("/list")
async def list_careers():
    """Get all available careers"""
    return {"careers": list(CAREERS.keys()), "count": len(CAREERS)}

@router.get("/{career_name}")
async def get_career_details(career_name: str):
    """Get details for a specific career"""
    if career_name not in CAREERS:
        raise HTTPException(status_code=404, detail="Career not found")
    return CAREERS[career_name]

@router.post("/analyze", response_model=Dict)
async def analyze_skills(user_input: UserSkillsInput):
    """Analyze skills and suggest career matches"""
    
    suggestions = []
    
    for career_name, career_data in CAREERS.items():
        # Calculate match score
        career_skills = career_data["skills"]
        total_weight = 0
        weighted_score = 0
        
        for skill, required_level in career_skills.items():
            user_level = user_input.skills.get(skill, 0)
            skill_match = min(user_level / required_level, 1.0)
            weighted_score += skill_match * required_level
            total_weight += required_level
        
        match_score = round((weighted_score / total_weight) * 100, 2) if total_weight > 0 else 0
        
        # Count gaps
        gaps = []
        for skill, required_level in career_skills.items():
            user_level = user_input.skills.get(skill, 0)
            if user_level < required_level:
                gaps.append({
                    "skill": skill,
                    "current": user_level,
                    "required": required_level,
                    "gap": required_level - user_level
                })
        
        # Estimate timeline (simplified)
        total_gap = sum(g["required"] - user_input.skills.get(g["skill"], 0) for g in gaps if g["required"] > user_input.skills.get(g["skill"], 0))
        est_months = max(3, min(24, int(total_gap * 1.5)))
        
        suggestions.append({
            "career": career_name,
            "title": career_data["title"],
            "match_score": match_score,
            "gap_count": len(gaps),
            "gaps": gaps[:3],  # Top 3 gaps
            "estimated_months": est_months,
            "salary_range": career_data["salary_range"],
            "typical_roles": career_data["typical_roles"]
        })
    
    # Sort by match score
    suggestions.sort(key=lambda x: x["match_score"], reverse=True)
    
    # If target job specified, highlight it
    target_analysis = None
    if user_input.target_job and user_input.target_job in CAREERS:
        target_data = next((s for s in suggestions if s["career"] == user_input.target_job), None)
        if target_data:
            target_analysis = target_data
    
    return {
        "suggestions": suggestions[:5],  # Top 5 suggestions
        "target_analysis": target_analysis,
        "total_careers_analyzed": len(CAREERS)
    }