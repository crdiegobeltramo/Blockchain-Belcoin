from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="belcoin-blockchain",
    version="1.0.0",
    author="Belcoin Team",
    author_email="info@belcoin.org",
    description="A Bitcoin-like blockchain implementation in Python",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/belcoin-blockchain",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Internet :: WWW/HTTP :: HTTP Servers",
        "Topic :: Security :: Cryptography",
        "Topic :: System :: Distributed Computing",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    entry_points={
        "console_scripts": [
            "belcoin=main:main",
            "belcoin-node=main:main",
            "belcoin-demo=demo:main",
            "belcoin-test=test_api:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords="blockchain, bitcoin, cryptocurrency, python, mining, wallet",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/belcoin-blockchain/issues",
        "Source": "https://github.com/yourusername/belcoin-blockchain",
        "Documentation": "https://github.com/yourusername/belcoin-blockchain#readme",
    },
)
