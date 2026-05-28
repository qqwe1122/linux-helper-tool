# Linux Helper Tool

Полезная GUI-утилита для Linux, написанная на Python.

Программа умеет:

* показывать информацию о системе;
* показывать публичный IP;
* проверять использование диска;
* делать тест скорости чтения диска;
* блокировать IP через iptables.

---

# Установка

Сначала войти в root:

```bash
su
```

Установить зависимости:

```bash
apt update
apt install python3 python3-tk git -y
```

Выйти из root:

```bash
exit
```

---

# Скачивание проекта

```bash
git clone https://github.com/qqwe1122/linux-helper-tool.git
```

Перейти в папку проекта:

```bash
cd linux-helper-tool
```

Выдать права:

```bash
chmod +x linux-helper-gui
```

---

# Запуск программы

```bash
./linux-helper-gui
```

---

# Возможности программы

## System info

Показывает:

* hostname;
* версию Linux;
* архитектуру;
* RAM;
* информацию о диске.

## Public IP

Показывает внешний IP адрес.

## Disk usage

Показывает использование диска.

## Read speed test

Делает benchmark скорости чтения диска.

## Block IP

Блокирует IP через iptables.

---

# Структура проекта

```text
linux-helper-tool/
├── linux_helper/
│   ├── gui.py
│   ├── cli.py
│   └── __init__.py
├── linux-helper-gui
├── README.md
└── tests/
```

---

# Используемые технологии

* Python 3
* Tkinter
* Linux shell commands
* iptables

---

# Автор

Учебный проект Linux Utility.
