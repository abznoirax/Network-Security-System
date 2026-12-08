from setuptools import find_packages, setup
from typing import List

def get_requirements() -> List[str]:
    requiremetn_lst: List[str] = []

    try:
        with open('requirements.txt', 'r') as file:
            lines = file.readlines()
            for line in lines:
                requirement = line.strip()
                if requirement and requirement != '-e .':
                    requiremetn_lst.append(requirement)

    except FileNotFoundError:
        print("requiremtns.txt file not found.")

    return requiremetn_lst

setup(
    name="NetworkSecurity",
    version="0.0.1",
    author="Abolfazl Mansoori",
    author_email="abomansoori83@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()
)