# UI-тесты Stellar Burgers

Для запуска нужны Chrome, Firefox и Allure. Каждый тест выполняется в обоих браузерах в фоновом режиме.

```bash
pip install -r requirements.txt
pytest --alluredir=allure-results --clean-alluredir
allure generate allure-results --single-file --clean -o allure-report
```

Для одного браузера запустить `pytest -k chrome` или `pytest -k firefox`.

[Отчёт Allure](allure-report/index.html)
