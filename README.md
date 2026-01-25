# DevOps Packaging Repository

Этот репозиторий содержит файлы для пакетирования двухуровневого приложения.

## Содержание

### 1. Файл rules.sh
Скрипт для настройки фаервола на Ubuntu (Backend машина).

### 2. Пакет Backend API (.deb)
- Файлы для сборки Debian пакета
- Control файл
- Systemd unit файл
- Конфигурация

### 3. Пакет Proxy API (RPM)
- Spec файл для сборки RPM
- Исходные файлы Python приложения
- Systemd unit файл

## Использование

### Backend API (Ubuntu)
```bash
sudo dpkg -i backend-api_1.0.deb
```

### Proxy API (CentOS)
```bash
sudo dnf install ~/rpmbuild/RPMS/noarch/proxy-api-*.rpm
```

### Настройка фаервола
```bash
sudo chmod +x rules.sh
sudo ./rules.sh
```

## Лицензия
```text
MIT License

Copyright (c) 2026 Arskain
```
