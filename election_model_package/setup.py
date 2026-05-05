"""
Setup configuration for Nigeria Presidential Election 2027 Prediction Model
This makes the model installable as a Python package (like APK for apps)
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="election-predictor",
    version="1.0.0",
    author="Daniel Taiwo",
    author_email="taiwodanieloluwashola@gmail.com",
    description="Nigeria 2027 Presidential Election Prediction Model",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/daniel-dev-create/election-predictor",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires=">=3.8",
    install_requires=[
        "pandas>=1.3.0",
        "numpy>=1.21.0",
        "scikit-learn>=0.24.0",
        "matplotlib>=3.4.0",
        "seaborn>=0.11.0",
    ],
    include_package_data=True,
    package_data={
        'election_predictor': ['trained_models/*.pkl'],
    },
    entry_points={
        'console_scripts': [
            'election-predict=election_predictor.cli:main',
        ],
    },
)
