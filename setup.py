from setuptools import setup, find_packages

setup(
    name="markdown-to-files",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        'click>=8.0.0',
        'pyyaml>=6.0',
        'colorama>=0.4.0',
        'jinja2>=3.0.0',
    ],
    entry_points={
        'console_scripts': [
            'mdf=cli:cli',
        ],
    },
    author="Jahanzeb Ahmed",
    description="Generate project structures from markdown",
    long_description=open('README.md').read(),
    long_description_content_type="text/markdown",
)