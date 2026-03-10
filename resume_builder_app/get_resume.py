from google import genai
from google.genai import types
import os


def generate_ai_resume(data):

    # API key from environment variable (secure)
    client = genai.Client(api_key="AIzaSyBH1L9O_8PV_cHoD080gZ8MO0TLlHoJElo")

    username = data.get("username")
    job_role = data.get("job_role")
    profile = data.get("profile")
    email = data.get("email")
    github = data.get("github")
    linkedin = data.get("linkedin")
    profile_picture = data.get("profile_picture")

    education = data.get("education")
    skills = data.get("skills")
    internships = data.get("internships")
    projects = data.get("projects")
    languages = data.get("languages")
    certifications = data.get("certifications")
    experiences = data.get("experiences")

    prompt = f"""
    Create an ATS-friendly professional resume for the following user.

    Name: {username}
    Target Job Role: {job_role}

    Profile: {profile}

    Email: {email}
    Github: {github}
    Linkedin: {linkedin}

    Profile Picture: {profile_picture if profile_picture else "Not provided"}

    Education: {education}

    Skills: {skills}

    Internships: {internships}

    Projects: {projects}

    Languages: {languages}

    Certifications: {certifications}

    Experience: {experiences}

    Generate a clean structured professional resume.
    """

    try:
        response = client.models.generate_content(

            model="gemini-2.5-flash",

            contents=prompt,

            config=types.GenerateContentConfig(

                system_instruction="You are a professional resume writer. Return ONLY JSON.",

                response_mime_type="application/json",

                response_schema={
                    "type": "OBJECT",
                    "properties": {

                        "name": {"type": "STRING"},

                        "job_role": {"type": "STRING"},

                        "email": {"type": "STRING"},

                        "github": {"type": "STRING"},

                        "linkedin": {"type": "STRING"},

                        "summary": {"type": "STRING"},

                        "skills": {
                            "type": "ARRAY",
                            "items": {"type": "STRING"}
                        },

                        "education": {
                            "type": "ARRAY",
                            "items": {"type": "STRING"}
                        },

                        "experience": {
                            "type": "ARRAY",
                            "items": {"type": "STRING"}
                        },

                        "projects": {
                            "type": "ARRAY",
                            "items": {"type": "STRING"}
                        },

                        "internships": {
                            "type": "ARRAY",
                            "items": {"type": "STRING"}
                        },

                        "certifications": {
                            "type": "ARRAY",
                            "items": {"type": "STRING"}
                        },

                        "languages": {
                            "type": "ARRAY",
                            "items": {"type": "STRING"}
                        }
                    },

                    "required": [
                        "name",
                        "job_role",
                        "email",
                        "summary",
                        "skills",
                        "education"
                    ]
                }
            )
        )

        return response.parsed

    except Exception as e:
        return {"error": str(e)}


# from google import genai
# from google.genai import types


# def generate_ai_resume(data):

#     client = genai.Client(api_key="AIzaSyBH1L9O_8PV_cHoD080gZ8MO0TLlHoJElo")

#     username = data.get("username")
#     job_role = data.get("job_role")
#     profile = data.get("profile")
#     email = data.get("email")
#     github = data.get("github")
#     linkedin = data.get("linkedin")
#     education = data.get("education")
#     profile_picture = data.get('profile_picture')
#     skills = data.get("skills")
#     internships = data.get("internships")
#     projects = data.get("projects")
#     languages = data.get("languages")
#     certifications = data.get("certifications")
#     experiences = data.get("experiences")

#     prompt = f"""
#     Create a professional resume for the following user.

#     Username: {username}
#     Target Job Role: {job_role}

#     Profile: {profile}

#     Email : {email}

#     Github : {github}

#     Linkedin : {linkedin}

#     Profile Picture: {profile_picture}

#     Education: {education}

#     Skills: {skills}

#     Internships: {internships}

#     Projects: {projects}

#     Languages: {languages}

#     Certifications: {certifications}

#     Experience: {experiences}

#     Generate a clean professional resume.
#     """

#     try:
#         response = client.models.generate_content(

#             model="gemini-2.5-flash",

#             contents=prompt,

#             config=types.GenerateContentConfig(

#                 system_instruction="You are a professional resume writer. Return ONLY JSON.",

#                 response_mime_type="application/json",

#                 response_schema={
#                     "type": "OBJECT",
#                     "properties": {

#                         "name": {"type": "STRING"},

#                         "job_role": {"type": "STRING"},

#                         "email" : {"type" : "STRING"},

#                         "github": {"type": "STRING"},

#                         "linkedin": {"type": "STRING"},

#                         "summary": {"type": "STRING"},

#                         "skills": {
#                             "type": "ARRAY",
#                             "items": {"type": "STRING"}
#                         },

#                         "education": {
#                             "type": "ARRAY",
#                             "items": {"type": "STRING"}
#                         },

#                         "experience": {
#                             "type": "ARRAY",
#                             "items": {"type": "STRING"}
#                         },

#                         "projects": {
#                             "type": "ARRAY",
#                             "items": {"type": "STRING"}
#                         },

#                         "internships": {
#                             "type": "ARRAY",
#                             "items": {"type": "STRING"}
#                         },

#                         "certifications": {
#                             "type": "ARRAY",
#                             "items": {"type": "STRING"}
#                         },

#                         "languages": {
#                             "type": "ARRAY",
#                             "items": {"type": "STRING"}
#                         }
#                     }
#                 }
#             )
#         )

#         return response.parsed

#     except Exception as e:
#         return {"error": str(e)}

