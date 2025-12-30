import os
from typing import Optional, List
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from dotenv import load_dotenv

# Load environment variables (e.g., OPENAI_API_KEY)
load_dotenv()

# Initialize the LLM
# You can swap this with ChatGoogleGenerativeAI or other models as needed.
llm = ChatGroq(model=os.getenv("OPENAI_MODEL"), temperature=0.7)

@tool
def enhance_resume(job_role: str, current_resume_content: str) -> str:
    """
    Revise a resume for a specific job role.
    Highlights measurable achievements, uses strong action verbs, and includes keywords.
    """
    prompt = (
        f"Revise my resume for {job_role}. "
        "Highlight measurable achievements, use strong action verbs, and include keywords that recruiters actively search for.\n\n"
        f"Current Resume Content:\n{current_resume_content}"
        "Share a markdown formatted resume so i can export it easily."
    )
    response = llm.invoke(prompt)
    return response.content

@tool
def create_cover_letter(job_role: str, company_name: str, candidate_details: str) -> str:
    """
    Craft a concise, confident cover letter for a specific job role at a company.
    """
    prompt = (
        f"Craft a concise, confident cover letter for {job_role} at {company_name}. "
        "Make it personalized, professional, and specifically tailored to this position.\n\n"
        f"Candidate Details:\n{candidate_details}"
    )
    response = llm.invoke(prompt)
    return response.content

@tool
def enhance_linkedin_about(target_role: str, current_about_section: Optional[str] = "") -> str:
    """
    Revise the LinkedIn About section to position the candidate as a top candidate for a target role.
    """
    prompt = (
        f"Revise my LinkedIn About section to position me as a top candidate for {target_role}. "
        "Focus on credibility, clarity, and genuine personality traits.\n\n"
        f"Current About Section:\n{current_about_section}"
    )
    response = llm.invoke(prompt)
    return response.content

@tool
def generate_interview_questions(job_role: str) -> str:
    """
    Generate 10 common interview questions for a job role and provide natural, confident responses.
    """
    prompt = (
        f"Generate 10 common interview questions for {job_role} and provide natural, confident responses "
        "that genuinely sound conversational and human."
    )
    response = llm.invoke(prompt)
    return response.content

@tool
def transform_skills_for_transition(
    target_role_or_industry: str,
    current_experience_summary: str
) -> str:
    """
    Reposition experience to align with a new industry or role.
    Highlights transferable skills and measurable value.
    """
    prompt = (
        f"Reposition my experience to align with {target_role_or_industry}. "
        "Highlight transferable skills and demonstrate clear measurable value.\n\n"
        f"Current Experience Summary:\n{current_experience_summary}"
    )
    response = llm.invoke(prompt)
    return response.content

@tool
def draft_recruiter_message(job_role: str, recruiter_name: Optional[str] = "the recruiter") -> str:
    """
    Compose a brief LinkedIn message to recruiters for a job role.
    """
    prompt = (
        f"Compose a brief LinkedIn message to {recruiter_name} for {job_role}. "
        "Keep it warm, concise, and compelling—with a crystal clear call to action."
    )
    response = llm.invoke(prompt)
    return response.content

@tool
def draft_follow_up_email(job_role: str, interview_context: Optional[str] = "") -> str:
    """
    Develop a follow-up email to HR after an interview.
    """
    context_str = f"Context: {interview_context}\n" if interview_context else ""
    prompt = (
        f"Develop a follow-up email to HR after an interview for {job_role}. "
        f"{context_str}"
        "Make it polite, memorable, and articulate exactly why I'm the ideal fit."
    )
    response = llm.invoke(prompt)
    return response.content

# List of tools
tools_list = [
    enhance_resume,
    create_cover_letter,
    enhance_linkedin_about,
    generate_interview_questions,
    transform_skills_for_transition,
    draft_recruiter_message,
    draft_follow_up_email
]
