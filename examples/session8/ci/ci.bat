
:: 1. lépés: A pipeline előfeltételeinek telepítése, a környezet konfigurálása
echo A környezet előkészítése...
pip install flake8 mypy pytest pytest-cov || exit /b 1

:: 2. lépés: Kódelemző eszközök futtatása
echo Kód ellenőrzése...
flake8 --ignore=D100,D103,WPS421,WPS110,WPS305 character_count.py || exit /b 1
mypy character_count.py || exit /b 1

:: 3. lépés: Tesztek futtatása és a lefedettség ellenőrzése
echo Tesztek futtatása...
pytest --cov=character_count --cov-fail-under=50 || exit /b 1

:: 4. lépés: A Docker kép építése a kódhoz
echo Docker image létrehozása...
docker build -t character-counter . || exit /b 1

:: 5. lépés: Docker konténerek feltöltése egy tárolóba
echo Docker image feltöltése...
echo ...Docker push szimulálása...