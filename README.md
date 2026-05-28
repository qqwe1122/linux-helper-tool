# Linux Helper Tool GUI

Простая полезная утилита для Linux с графическим интерфейсом и CLI.

## Что умеет

- показывает информацию о системе;
- показывает публичный IP;
- показывает свободное место на диске;
- делает тест скорости чтения диска;
- блокирует IP через `iptables`;
- запускается как обычное приложение через `linux-helper-gui`.

## Установка на Linux

### 1. Установить нужные пакеты

```bash
sudo apt update
sudo apt install -y python3 python3-tk git iptables
```

Если ты уже root, пиши без `sudo`:

```bash
apt update
apt install -y python3 python3-tk git iptables
```

### 2. Скачать проект

```bash
git clone https://github.com/qqwe1122/linux-helper-tool.git
cd linux-helper-tool
```

### 3. Сделать запуск

```bash
chmod +x install.sh linux-helper linux-helper-gui
./install.sh
```

## Запуск GUI

Самый надежный запуск из папки проекта:

```bash
./linux-helper-gui
```

Если установка прошла нормально, можно запускать так:

```bash
linux-helper-gui
```

## Запуск CLI

```bash
./linux-helper info
./linux-helper ip
./linux-helper disk
./linux-helper read-speed
```

Блокировка IP:

```bash
sudo ./linux-helper block-ip 1.2.3.4
```

Если ты root:

```bash
./linux-helper block-ip 1.2.3.4
```

## Тестирование

```bash
python3 -m unittest discover
```

## Важно

В этой версии нет `pip install -e .`, `pyproject.toml`, `venv` и сложной сборки.  
Проект запускается напрямую через Python, поэтому установка проще и надежнее.
