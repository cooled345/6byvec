## 1. Проверка установки Python

### macOS

```bash
python3 --version
```

### Windows

```cmd
python --version

или

py --version
```

---
## 2. Создание виртуального окружения

Перейдите в папку проекта:

```bash
cd path/to/your/project
```

### macOS

```bash
python3 -m venv venv_name
```

### Windows
```cmd
python -m venv venv_name

или

py -m venv venv_name
```

---
## 3. Активация виртуального окружения

### macOS (Terminal)

```bash
source venv_name/bin/activate
```

### Windows (CMD)
```cmd
venv_name\Scripts\activate.bat
```

### Windows (PowerShell)

```ps1
venv_name\Scripts\Activate.ps1
```

> После активации в командной строке появится префикс `(venv_name)`
---

## 4. Обновление pip

### Для обеих ОС (в активированном окружении):

```bash
pip install --upgrade pip
```

Проверка версии:

```bash
pip --version
```

---

## 5. Установка пакетов

```bash
pip install -r requirements.txt
```

---

## 6. Деактивация окружения

### Для обеих ОС:

```bash
deactivate
```
---
