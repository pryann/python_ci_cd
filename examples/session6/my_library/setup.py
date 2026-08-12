from setuptools import setup, find_packages

setup(
    name="my_library",  # A csomag neve
    version="0.1",  # A csomag verziója
    packages=find_packages(),  # A csomagban található Python modulok automatikus megtalálása és beillesztése
    author="Your Name",  # A csomag szerzője
    author_email="your.email@example.com",  # A szerző e-mail címe
    description="Ez egy példa Python library.",  # Rövid leírás a csomagról
    python_requires='>=3.6',  # A szükséges Python verzió
)