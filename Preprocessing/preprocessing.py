from Preprocessing.cleaned_resume import clean_text
from Preprocessing.tokenizer import tokenize_text
from Preprocessing.skill_extractor import extract_skills
from Preprocessing.section_splitter import split_sections
from Preprocessing.entity_extractor import extract_entities


resume = """
Rahul Sharma

Python Developer

Skills:
Python AWS SQL

Experience:
Google Software Engineer

Education:
B.Tech
"""


cleaned = clean_text(resume)


tokens = tokenize_text(cleaned)


skills = extract_skills(cleaned)


sections = split_sections(cleaned)


entities = extract_entities(resume)


print(skills)
print(sections)
print(entities)