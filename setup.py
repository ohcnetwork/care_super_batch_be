#!/usr/bin/env python

"""The setup script for super_batch_request — Super Batch Request plug for CARE."""

from setuptools import find_packages, setup

with open("README.md") as readme_file:
    readme = readme_file.read()

requirements = [
    "django",
    "djangorestframework",
    "pydantic>=2.0",
    "drf-spectacular",
    "jsonpath-ng==1.7.0",
    "django-environ",
]

test_requirements = []

setup(
    author="Open Healthcare Network",
    author_email="info@ohc.network",
    python_requires=">=3.13",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Natural Language :: English",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.13",
    ],
    description="Super Batch Request plug for CARE — chained, transactional batch API with JSONPath replacements.",
    install_requires=requirements,
    license="MIT license",
    long_description=readme,
    long_description_content_type="text/markdown",
    include_package_data=True,
    keywords="super_batch_request",
    name="super_batch_request",
    packages=find_packages(include=["super_batch_request", "super_batch_request.*"]),
    test_suite="tests",
    tests_require=test_requirements,
    url="https://github.com/ohcnetwork/care_super_batch_be",
    version="0.1.0",
    zip_safe=False,
)
