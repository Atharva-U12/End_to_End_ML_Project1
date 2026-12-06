from setuptools import find_packages,setup
from typing import List

HYPHEN_E_DOT = "-e ."


def get_requirements(file_path:str) -> list[str]:
    '''
    This Function Installs all the required libraries 
    '''
    requirements = []
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        requirements = [req.replace("\n","") for req in requirements]

        if HYPHEN_E_DOT in requirements:
            requirements.remove(HYPHEN_E_DOT)

    return requirements 


setup(
name = "End_to_End_ML_Project1",
version= "0.0.1" ,
author= "Atharva Uttekar",
author_email="atharvauttekar1@gmail.com",
packages= find_packages(),
requires= get_requirements("requirements.txt")
)