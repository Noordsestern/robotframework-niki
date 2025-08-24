"""
Setup-Skript für Robot Framework Niki
"""

from setuptools import setup, find_packages
from pathlib import Path

# Lese README für lange Beschreibung
readme_path = Path(__file__).parent / "README.md"
long_description = readme_path.read_text(encoding="utf-8") if readme_path.exists() else ""

setup(
    name="robot-framework-niki",
    version="1.0.0",
    author="Robot Framework Niki Team", 
    author_email="info@imbus.de",
    description="Lernspiel für Robot Framework mit Niki dem Roboter",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/imbus/robot-framework-niki",
    project_urls={
        "Bug Reports": "https://github.com/imbus/robot-framework-niki/issues",
        "Source": "https://github.com/imbus/robot-framework-niki",
        "Documentation": "https://github.com/imbus/robot-framework-niki/wiki",
    },
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "Intended Audience :: Developers",
        "Topic :: Education",
        "Topic :: Software Development :: Testing",
        "Topic :: Games/Entertainment :: Puzzle Games",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9", 
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
        "Framework :: Robot Framework",
        "Framework :: Robot Framework :: Library",
    ],
    keywords="robot framework, education, game, programming, learning, niki",
    python_requires=">=3.8",
    install_requires=[
        "robotframework>=4.0.0",
        "pygame>=2.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
            "black>=21.0",
            "flake8>=3.8",
            "mypy>=0.900",
        ],
        "editor": [
            "tkinter",  # Für Level-Editor (meist bereits in Python enthalten)
        ],
    },
    package_data={
        "robot_framework_niki": [
            "assets/**/*",
            "levels/**/*.json",
        ],
    },
    include_package_data=True,
    entry_points={
        "console_scripts": [
            "robot-niki=robot_framework_niki.cli:main",
            "niki-level-editor=robot_framework_niki.level_editor:main",
        ],
    },
    zip_safe=False,
)
