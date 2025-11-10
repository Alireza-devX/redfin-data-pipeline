from setuptools import setup, find_packages

setup(
    name="redfin_pipeline",
    version="0.1.1",
    author="Alireza Sanjerani",
    author_email="alireza.devx@gmail.com",

    url="https://github.com/Alireza-devX/redfin-data-pipeline",
    description="An ETL pipeline for processing Redfin housing market data.",
    license="MIT",

    package_dir={"": "src"},
    packages=find_packages(where="src"),
    install_requires=[
        "pandas",
        "pyarrow",
        "PyYAML",
        "ipykernel",
    ],

    python_requires=">=3.8",
)
