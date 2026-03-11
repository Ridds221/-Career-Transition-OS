from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from typing import Dict, Optional, List, Any

router = APIRouter(prefix="/career", tags=["career"])

# Enhanced career database with bridge jobs and learning resources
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
        "typical_roles": ["High School Teacher", "Elementary Teacher", "Special Ed Teacher"],
        "bridge_jobs": [
            {"title": "Corporate Trainer", "duration_months": 3, "salary_range": [50000, 70000], "description": "Transition from teaching to corporate training", "key_skills": ["Communication", "Presentation", "Curriculum Design"]},
            {"title": "Curriculum Developer", "duration_months": 6, "salary_range": [55000, 80000], "description": "Develop educational materials for organizations", "key_skills": ["Instructional Design", "Writing", "Subject Matter Expertise"]},
            {"title": "Education Consultant", "duration_months": 12, "salary_range": [60000, 90000], "description": "Advise schools and companies on educational programs", "key_skills": ["Consulting", "Program Evaluation", "Strategic Planning"]}
        ],
        "learning_resources": {
            "communication": [
                {"title": "Effective Communication Course", "platform": "Coursera", "url": "https://www.coursera.org/learn/effective-communication", "duration_weeks": 8, "cost": "Free", "level": "Beginner"},
                {"title": "Public Speaking Masterclass", "platform": "Udemy", "url": "https://www.udemy.com/course/public-speaking", "duration_weeks": 10, "cost": "$49.99", "level": "Intermediate"}
            ],
            "curriculum_design": [
                {"title": "Instructional Design Fundamentals", "platform": "edX", "url": "https://www.edx.org/course/instructional-design", "duration_weeks": 12, "cost": "Free", "level": "Beginner"}
            ]
        }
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
        "typical_roles": ["Instructional Designer", "Learning Experience Designer", "eLearning Developer"],
        "bridge_jobs": [
            {"title": "Junior Instructional Designer", "duration_months": 6, "salary_range": [50000, 65000], "description": "Entry-level role creating learning materials", "key_skills": ["Authoring Tools", "Storyboarding", "Curriculum Design"]},
            {"title": "eLearning Developer", "duration_months": 9, "salary_range": [55000, 75000], "description": "Focus on creating digital learning experiences", "key_skills": ["Articulate", "Adobe Captivate", "Video Editing"]},
            {"title": "Learning Consultant", "duration_months": 12, "salary_range": [60000, 85000], "description": "Advise organizations on learning strategies", "key_skills": ["Consulting", "Needs Analysis", "Program Evaluation"]}
        ],
        "learning_resources": {
            "authoring_tools": [
                {"title": "Articulate 360 Masterclass", "platform": "LinkedIn Learning", "url": "https://www.linkedin.com/learning/articulate-360", "duration_weeks": 15, "cost": "$29.99/month", "level": "Intermediate"},
                {"title": "Adobe Captivate Essential Training", "platform": "LinkedIn Learning", "url": "https://www.lynda.com/Captivate-tutorials", "duration_weeks": 12, "cost": "$29.99/month", "level": "Beginner"}
            ],
            "learning_theories": [
                {"title": "Learning Theories for Instructional Design", "platform": "Coursera", "url": "https://www.coursera.org/learn/learning-theories", "duration_weeks": 25, "cost": "Free", "level": "Intermediate"}
            ]
        }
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
        "typical_roles": ["Project Manager", "Program Manager", "Scrum Master"],
        "bridge_jobs": [
            {"title": "Project Coordinator", "duration_months": 3, "salary_range": [45000, 60000], "description": "Support project managers with documentation and scheduling", "key_skills": ["Organization", "Communication", "Scheduling"]},
            {"title": "Junior Project Manager", "duration_months": 6, "salary_range": [55000, 75000], "description": "Manage small projects under supervision", "key_skills": ["Project Planning", "Team Coordination", "Risk Management"]},
            {"title": "Scrum Master", "duration_months": 9, "salary_range": [65000, 90000], "description": "Facilitate agile processes and remove impediments", "key_skills": ["Agile", "Facilitation", "Coaching"]}
        ],
        "learning_resources": {
            "project_management": [
                {"title": "Google Project Management Certificate", "platform": "Coursera", "url": "https://www.coursera.org/professional-certificates/google-project-management", "duration_weeks": 24, "cost": "$39/month", "level": "Beginner"},
                {"title": "PMP Certification Prep", "platform": "Udemy", "url": "https://www.udemy.com/course/pmp-certification", "duration_weeks": 40, "cost": "$89.99", "level": "Advanced"}
            ],
            "agile": [
                {"title": "Agile Fundamentals", "platform": "Scrum Study", "url": "https://www.scrumstudy.com/certification/agile-master", "duration_weeks": 20, "cost": "$299", "level": "Intermediate"}
            ]
        }
    },
    "event_manager": {
        "title": "Event Manager",
        "skills": {
            "project_management": 8,
            "communication": 9,
            "time_management": 8,
            "problem_solving": 7,
            "customer_service": 8,
            "leadership": 7,
            "budgeting": 7,
            "negotiation": 6
        },
        "salary_range": [50000, 85000],
        "typical_roles": ["Event Manager", "Event Coordinator", "Meeting Planner"],
        "bridge_jobs": [
            {"title": "Event Assistant", "duration_months": 3, "salary_range": [35000, 45000], "description": "Support event planning and execution", "key_skills": ["Organization", "Customer Service", "Logistics"]},
            {"title": "Meeting Planner", "duration_months": 6, "salary_range": [40000, 55000], "description": "Plan and coordinate meetings and conferences", "key_skills": ["Venue Selection", "Catering", "Scheduling"]},
            {"title": "Wedding Coordinator", "duration_months": 9, "salary_range": [45000, 60000], "description": "Specialize in wedding planning and coordination", "key_skills": ["Client Management", "Vendor Relations", "Design"]}
        ],
        "learning_resources": {
            "event_planning": [
                {"title": "Certified Meeting Professional (CMP)", "platform": "Events Council", "url": "https://www.eventscouncil.org/CMP", "duration_weeks": 12, "cost": "$500", "level": "Advanced"},
                {"title": "Event Planning Fundamentals", "platform": "Udemy", "url": "https://www.udemy.com/course/event-planning", "duration_weeks": 15, "cost": "$49.99", "level": "Beginner"}
            ]
        }
    }
}

class UserSkillsInput(BaseModel):
    skills: Dict[str, int]
    current_job: Optional[str] = None
    target_job: Optional[str] = None

class CareerResponse(BaseModel):
    career: str
    title: str
    match_score: float
    gap_count: int
    gaps: List[Dict[str, Any]]
    estimated_months: int
    salary_range: List[int]
    typical_roles: List[str]
    bridge_jobs: Optional[List[Dict[str, Any]]] = None
    learning_resources: Optional[Dict[str, List[Dict[str, Any]]]] = None

# ---------- SPECIFIC ROUTES FIRST (MUST COME BEFORE /{career_name}) ----------

@router.get("/list")
async def list_careers():
    """Get all available careers"""
    return {
        "careers": list(CAREERS.keys()),
        "count": len(CAREERS),
        "message": "Career list retrieved successfully"
    }

@router.get("/bridge-jobs")
async def get_bridge_jobs(
    current_career: str = Query(..., description="Current job title"),
    target_career: str = Query(..., description="Target job title")
):
    """
    Get bridge jobs between current and target career.
    Returns a list of intermediate roles with timelines and salary ranges.
    """
    if target_career not in CAREERS:
        return {
            "bridge_jobs": [],
            "message": "Target career not found",
            "current_career": current_career,
            "target_career": target_career
        }
    
    bridge_jobs = CAREERS[target_career].get("bridge_jobs", [])
    
    return {
        "bridge_jobs": bridge_jobs,
        "current_career": current_career,
        "target_career": target_career,
        "count": len(bridge_jobs)
    }

@router.get("/learning-resources")
async def get_learning_resources(
    skills: str = Query(..., description="Comma-separated list of skill names")
):
    """
    Get learning resources for specified skills.
    Aggregates resources from all careers in the database.
    """
    skill_list = [s.strip() for s in skills.split(",")]
    
    # Build a unified map of skill -> resources from all careers
    skill_to_resources = {}
    for career_data in CAREERS.values():
        for skill, resources in career_data.get("learning_resources", {}).items():
            if skill not in skill_to_resources:
                skill_to_resources[skill] = []
            # Avoid duplicate entries (simple check by URL)
            existing_urls = {r.get("url") for r in skill_to_resources[skill]}
            for res in resources:
                if res.get("url") not in existing_urls:
                    skill_to_resources[skill].append(res)
    
    # Build response for requested skills
    resources = []
    for skill in skill_list:
        if skill in skill_to_resources:
            resources.append({
                "skill": skill,
                "courses": skill_to_resources[skill]
            })
        else:
            # Provide generic fallback resources
            resources.append({
                "skill": skill,
                "courses": [
                    {
                        "title": f"{skill.replace('_', ' ').title()} Fundamentals",
                        "platform": "Coursera",
                        "url": f"https://www.coursera.org/search?query={skill}",
                        "duration_weeks": 8,
                        "cost": "Free trial",
                        "level": "Beginner"
                    },
                    {
                        "title": f"Advanced {skill.replace('_', ' ').title()}",
                        "platform": "Udemy",
                        "url": f"https://www.udemy.com/courses/search/?q={skill}",
                        "duration_weeks": 12,
                        "cost": "$49.99",
                        "level": "Intermediate"
                    }
                ]
            })
    
    return {
        "resources": resources,
        "skills_requested": skill_list,
        "count": len(resources)
    }

# ---------- PARAMETERIZED ROUTE LAST ----------

@router.get("/{career_name}")
async def get_career_details(career_name: str):
    """Get details for a specific career"""
    if career_name not in CAREERS:
        raise HTTPException(status_code=404, detail="Career not found")
    return CAREERS[career_name]

# ---------- POST ROUTES ----------

@router.post("/analyze", response_model=Dict)
async def analyze_skills(user_input: UserSkillsInput):
    """Analyze skills and suggest career matches with timeline"""
    
    suggestions = []
    
    for career_name, career_data in CAREERS.items():
        career_skills = career_data["skills"]
        user_skills = user_input.skills
        
        # Calculate match score
        total_weight = 0
        weighted_score = 0
        gaps = []
        
        for skill, required_level in career_skills.items():
            user_level = user_skills.get(skill, 0)
            
            if user_level < required_level:
                gaps.append({
                    "skill": skill,
                    "current": user_level,
                    "required": required_level,
                    "gap": required_level - user_level,
                    "priority": "high" if (required_level - user_level) >= 3 else "medium"
                })
            
            skill_match = min(user_level / required_level, 1.0)
            weighted_score += skill_match * required_level
            total_weight += required_level
        
        match_score = round((weighted_score / total_weight) * 100, 2) if total_weight > 0 else 0
        
        # Calculate estimated timeline based on skill gaps
        total_gap = sum(g["required"] - user_skills.get(g["skill"], 0) for g in gaps)
        
        # Timeline formula: base 3 months + 1 month per skill gap point, capped at 24 months
        estimated_months = min(24, max(3, int(total_gap * 1.2)))
        
        # Get bridge jobs for this career
        bridge_jobs = career_data.get("bridge_jobs", [])
        
        # Get learning resources for gap skills
        learning_resources = {}
        all_resources = career_data.get("learning_resources", {})
        
        for gap in gaps[:3]:  # Only get resources for top 3 gaps
            skill_name = gap["skill"]
            if skill_name in all_resources:
                learning_resources[skill_name] = all_resources[skill_name]
        
        suggestions.append({
            "career": career_name,
            "title": career_data["title"],
            "match_score": match_score,
            "gap_count": len(gaps),
            "gaps": gaps[:5],  # Top 5 gaps
            "estimated_months": estimated_months,
            "salary_range": career_data["salary_range"],
            "typical_roles": career_data["typical_roles"],
            "bridge_jobs": bridge_jobs[:3],  # Top 3 bridge jobs
            "learning_resources": learning_resources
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
        "suggestions": suggestions[:5],
        "target_analysis": target_analysis,
        "total_careers_analyzed": len(CAREERS)
    }