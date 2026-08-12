from setuptools import setup, find_packages

setup(
    name="char_counter",  # A csomag neve
    version="0.1",  # A csomag verziója
    packages=find_packages(),  # Automatikusan megtalálja a csomagokat
    entry_points={
        'console_scripts': [
            'charcount=char_counter.cli:main',
        ],
    },
    author="Your Name",
    author_email="your.email@example.com",
    description="Egy egyszerű CLI eszköz, amely megszámolja egy fájlban található karakterek számát.",
    python_requires='>=3.6',
)