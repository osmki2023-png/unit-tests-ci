# Unit тести та CI/CD

- `product-catalog` — Java, Spring Boot. Тести: `src/test/java/.../ProductControllerTest.java`
- `order-service` — Python, FastAPI. Тести: `test_main.py`
- `.github/workflows/maven.yml` і `.github/workflows/python.yml` — GitHub Actions

## Запуск тестів

```bash
cd product-catalog
mvn package
```

```bash
cd order-service
pip install -r requirements.txt
pytest
```
