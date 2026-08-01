def split_sections(text):

    sections = {

        "skills": "",

        "experience": "",

        "education": ""

    }


    text = text.lower()


    if "skills" in text:

        sections["skills"] = text.split("skills")[1]


    if "experience" in text:

        sections["experience"] = text.split("experience")[1]


    if "education" in text:

        sections["education"] = text.split("education")[1]


    return sections