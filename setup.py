from setuptools import setup, find_packages

with open("README", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="kappa-stats",
    version="1.0.0",
    author="kappa-stats contributors",
    description="Cohen's Kappa and Weighted Kappa measures for inter-rater reliability",
    long_description=long_description,
    long_description_content_type="text/plain",
    url="https://github.com/mimakita/kappa-stats",
    py_modules=["kappa"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    install_requires=[
        "numpy>=1.19.0",
    ],
    entry_points={
        "console_scripts": [
            "kappa=kappa:main",
        ],
    },
)
