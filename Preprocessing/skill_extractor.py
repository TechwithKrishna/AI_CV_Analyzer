skills_list = [

    "python",
    "java",
    "sql",
    "aws",
    "docker",
    "machine learning",
    "tensorflow",
    "react"

]


def extract_skills(text):

    found = []


    text = text.lower()


    for skill in skills_list:

        if skill in text:

            found.append(skill)


    return found