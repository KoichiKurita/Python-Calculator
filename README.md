# Calculator Application

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen)

---

## 📌 Overview

This project is a desktop calculator application built with **Python (Tkinter)**.

It is designed as a **production-quality portfolio project**, focusing on:

- Layered architecture
- MVC pattern
- Full unit test coverage (business logic)
- Strict type hints
- CI/CD integration
- Docker support
- Pre-commit hooks
- Executable packaging

The purpose of this project is to demonstrate practical software engineering skills rather than only implementing a simple calculator.

---

## 🏗 Architecture

The project follows a **Layered Architecture + MVC pattern**.

### Domain Layer
- Pure business logic
- No framework dependency
- 100% unit-tested

### Application Layer
- Use case orchestration
- Connects domain logic to presentation

### Presentation Layer
- Tkinter GUI
- MVC structure
- Intentionally excluded from coverage

---

## 📂 Project Structure

```bat
calculator/
│
├── src/
│ └── calculator/
│ ├── domain/
│ ├── application/
│ ├── presentation/
│ └── main.py
│
├── tests/
├── pyproject.toml
├── Dockerfile
├── Makefile
├── .pre-commit-config.yaml
└── .github/workflows/build.yml
```


---

## 🧠 Technical Highlights

- ✅ src layout (prevents accidental relative imports)
- ✅ Editable install (`pip install -e .`)
- ✅ Strict type hints (mypy compatible)
- ✅ pytest + pytest-cov
- ✅ coverage.xml generation
- ✅ GitHub Actions CI
- ✅ Docker support
- ✅ Pre-commit hooks (black, flake8)
- ✅ PyInstaller executable packaging

---

## 🚀 Installation

Create virtual environment and install dependencies:

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -e .[dev]
```

---

## ▶ Run Application

```bash
python -m calculator.main
```

---

## 🧪 Run Tests

```bash
pytest
```

Coverage report will be displayed automatically.

---

## 📊 Generate Coverage XML

```bash
pytest --cov=calculator --cov-report=xml
```

This generates:

```bash
coverage.xml
```

Used in CI for reporting.

---

## 🐳 Run with Docker

Build image:

```bash
docker build -t calculator-app .
```

Run container:

```bash
docker run calculator-app
```

---

## 🖥 Build Windows Executable

```bash
pyinstaller --onefile --windowed -p src src/calculator/main.py
```

Executable will be created in:

```bash
dist/
```

---

## 🔄 Continuous Integration

GitHub Actions automatically:
- Installs dependencies
- Runs tests
- Generates coverage report

CI ensures environment parity between local and remote builds.

---

## 🧩 Design Decisions
### Why src layout?
Prevents accidental relative imports and enforces proper packaging.

### Why editable install?
Aligns local development behavior with CI environment.

### Why layered architecture?
Improves maintainability and testability.

### Why exclude GUI from coverage?
UI layers are not ideal for unit testing.
Business logic coverage is prioritized.

---

## 📈 Future Improvements

- Real-time coverage badge automation
- GUI test automation
- Logging integration
- Error handling improvements
- CLI mode support

---

## Development Note

This project was developed with the assistance of AI tools (ChatGPT) for architectural guidance, debugging, and best practices.

All integration, configuration, and final implementation were performed and validated by the author.

---

## 👤 Author

Koichi Kurita

---

## 📜 License

MIT License