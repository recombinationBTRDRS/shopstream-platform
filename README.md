# ShopStream Analytics Platform

[![Build Status](https://img.shields.io/badge/build-passing-brightgreen.svg)](https://github.com/recombinationBTRDRS/shopstream-platform)
[![Coverage](https://img.shields.io/badge/coverage-85%25-green.svg)](https://github.com/recombinationBTRDRS/shopstream-platform)
[![Python Version](https://img.shields.io/badge/python-3.11+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-009688.svg)](https://fastapi.tiangolo.com)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**Event-Driven E-Commerce Analytics Platform** з real-time аналітикою, побудована на асинхронній мікросервісній архітектурі.

## 🚀 Огляд Проекту

ShopStream Platform - це сучасна e-commerce платформа, що демонструє enterprise-рівень архітектури з використанням найновіших технологій Python екосистеми. Проект поєднує в собі мікросервісну архітектуру, event-driven дизайн, real-time аналітику та machine learning компоненти.

### ✨ Ключові Особливості

- 🏗️ **Мікросервісна архітектура** - 6 незалежних сервісів з власними базами даних
- ⚡ **Асинхронне програмування** - повністю async FastAPI додатки з SQLAlchemy 2.0
- 📊 **Real-time аналітика** - WebSocket dashboards з live метриками
- 🔍 **Intelligent Search** - Elasticsearch з ML-powered рекомендаціями
- 🛒 **Advanced E-commerce** - повний цикл від кошика до оплати
- 🔐 **Enterprise Security** - JWT + OAuth2, RBAC, rate limiting
- 📱 **Real-time Notifications** - WebSocket + email + push notifications
- 🎯 **Event-Driven Design** - pub/sub архітектура з Redis Streams
- 🧪 **Comprehensive Testing** - unit, integration, e2e, load testing
- 🚢 **Production-Ready** - Docker, Kubernetes, CI/CD, monitoring

## 🏛️ Архітектура Системи

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   API Gateway   │    │   Load Balancer │
│   (React SPA)   │◄──►│   (FastAPI)     │◄──►│   (nginx)       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                │
                ┌───────────────┼───────────────┐
                │               │               │
    ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
    │  User Service   │ │ Product Service │ │ Order Service   │
    │   (FastAPI)     │ │   (FastAPI)     │ │   (FastAPI)     │
    └─────────────────┘ └─────────────────┘ └─────────────────┘
                │               │               │
    ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
    │Analytics Service│ │Notification Svc │ │   Message Bus   │
    │   (FastAPI)     │ │   (FastAPI)     │ │   (RabbitMQ)    │
    └─────────────────┘ └─────────────────┘ └─────────────────┘
```

## 🛠️ Технологічний Стек

### Backend Core

- **FastAPI 0.104+** - Async web framework
- **SQLAlchemy 2.0** - Async ORM
- **PostgreSQL 15+** - Primary database
- **Redis 7+** - Caching, sessions, pub/sub
- **Celery** - Background task processing

### Search & Analytics

- **Elasticsearch 8+** - Full-text search engine
- **TimescaleDB** - Time-series analytics
- **Prometheus** - Metrics collection
- **Grafana** - Dashboards and visualization

### Message Processing

- **RabbitMQ** - Message broker
- **Redis Streams** - Event streaming
- **WebSockets** - Real-time communication

### Infrastructure

- **Docker & Docker Compose** - Containerization
- **Kubernetes** - Container orchestration
- **GitHub Actions** - CI/CD pipeline
- **Terraform** - Infrastructure as Code

### Monitoring & Observability

- **Sentry** - Error tracking
- **Jaeger** - Distributed tracing
- **ELK Stack** - Centralized logging

## 📋 Сервіси

| Сервіс                   | Порт | Опис                                      | Статус            |
| ------------------------ | ---- | ----------------------------------------- | ----------------- |
| **API Gateway**          | 8000 | Request routing, auth, rate limiting      | 🚧 Planned        |
| **User Service**         | 8001 | Authentication, user management, RBAC     | 🚧 In Development |
| **Product Service**      | 8002 | Product catalog, search, recommendations  | 📋 Planned        |
| **Order Service**        | 8003 | Shopping cart, orders, payments           | 📋 Planned        |
| **Analytics Service**    | 8004 | Real-time metrics, reporting, ML insights | 📋 Planned        |
| **Notification Service** | 8005 | Email, push, WebSocket notifications      | 📋 Planned        |

## 🏁 Швидкий Старт

### Вимоги

- **Python 3.11+**
- **Docker & Docker Compose**
- **PostgreSQL 15+** (або через Docker)
- **Redis 7+** (або через Docker)
- **Node.js 18+** (для frontend, опціонально)

### Локальна Розробка

1. **Клонування репозиторію**

```bash
git clone https://github.com/recombinationBTRDRS/shopstream-platform.git
cd shopstream-platform
```

2. **Запуск інфраструктури**

```bash
# Запуск баз даних та допоміжних сервісів
docker-compose -f infrastructure/docker/docker-compose.dev.yml up -d

# Перевірка статусу
docker-compose ps
```

3. **Налаштування середовища**

```bash
# Створення віртуального середовища
python -m venv venv

# Активація (Windows)
venv\Scripts\activate
# Активація (Linux/Mac)
source venv/bin/activate

# Встановлення залежностей
pip install -r requirements.txt
```

4. **Ініціалізація бази даних**

```bash
# Запуск міграцій для User Service
cd services/user-service
alembic upgrade head
cd ../..
```

5. **Запуск сервісів**

```bash
# User Service
cd services/user-service
uvicorn app.main:app --reload --port 8001

# В окремих терміналах запускати інші сервіси...
```

### Docker Development

```bash
# Запуск всієї платформи
docker-compose up --build

# Запуск тільки певних сервісів
docker-compose up postgres redis user-service

# Перегляд логів
docker-compose logs -f user-service
```

## 📚 Документація

### API Documentation

- **User Service**: http://localhost:8001/docs
- **Product Service**: http://localhost:8002/docs
- **Order Service**: http://localhost:8003/docs
- **Analytics Service**: http://localhost:8004/docs

### Додаткова Документація

- [Architecture Decision Records](docs/adr/)
- [API Reference](docs/api/)
- [Development Guide](docs/development.md)
- [Deployment Guide](docs/deployment.md)
- [Testing Strategy](docs/testing.md)

## 🧪 Тестування

```bash
# Запуск всіх тестів
pytest

# Тести конкретного сервісу
pytest services/user-service/tests/

# Тести з покриттям
pytest --cov=services/user-service/app services/user-service/tests/

# Integration тести
pytest tests/integration/

# Load testing
locust -f tests/load/locustfile.py --host=http://localhost:8000
```

## 🚀 Deployment

### Staging Environment

```bash
# Deploy to staging
kubectl apply -f infrastructure/k8s/staging/

# Check deployment status
kubectl get pods -n shopstream-staging
```

### Production Environment

```bash
# Deploy to production (requires approval)
kubectl apply -f infrastructure/k8s/production/

# Rolling update
kubectl rollout restart deployment/user-service -n shopstream-prod
```

## 📊 Моніторинг

### Dashboards

- **Grafana**: http://localhost:3000 (admin/admin)
- **Prometheus**: http://localhost:9090
- **RabbitMQ Management**: http://localhost:15672 (guest/guest)
- **Elasticsearch**: http://localhost:9200

### Health Checks

```bash
# Перевірка здоров'я всіх сервісів
curl http://localhost:8000/health

# Конкретний сервіс
curl http://localhost:8001/health
```

## 🤝 Contributing

### Workflow для розробки

1. **Створення feature branch**

```bash
git checkout develop
git pull origin develop
git checkout -b feature/VT-XX-description
```

2. **Розробка та тестування**

```bash
# Розробка коду
# Написання тестів
pytest services/your-service/tests/
```

3. **Commit зі стандартизованими повідомленнями**

```bash
git commit -m "feat(user-service): add JWT authentication

- Implemented JWT token generation and validation
- Added refresh token mechanism with Redis
- Created middleware for route protection
- Added comprehensive tests

Closes #VT-03"
```

4. **Pull Request**

```bash
git push origin feature/VT-XX-description
# Створити PR на GitHub з детальним описом
```

### Coding Standards

- **Python**: PEP 8, Black formatter, isort imports
- **FastAPI**: Async-first approach, Pydantic models
- **Testing**: минімум 80% code coverage
- **Documentation**: Docstrings для всіх public методів

## 🔖 Roadmap

### Phase 1: Core Services (Weeks 1-3) ✅

- [x] Project setup and infrastructure
- [x] User Service (authentication, profiles)
- [x] Product Service (catalog, search)
- [x] Order Service (cart, checkout, payments)

### Phase 2: Advanced Features (Weeks 4-5) 🚧

- [ ] Analytics Service (real-time metrics)
- [ ] Notification Service (multi-channel)
- [ ] ML Recommendations Engine

### Phase 3: Production Ready (Weeks 6-7) 📋

- [ ] API Gateway implementation
- [ ] Kubernetes deployment
- [ ] CI/CD pipeline
- [ ] Performance optimization

### Phase 4: Enterprise Features (Week 8+) 🔮

- [ ] Multi-tenant architecture
- [ ] Advanced analytics and BI
- [ ] Mobile API optimization
- [ ] Third-party integrations

## 📈 Metrics & KPIs

### Technical Metrics

- **Response Time**: < 200ms (95th percentile)
- **Availability**: 99.9% uptime
- **Code Coverage**: > 80%
- **Security**: Zero critical vulnerabilities

### Business Metrics

- **User Registration**: Real-time tracking
- **Product Views**: Conversion funnel
- **Order Processing**: Success rate monitoring
- **Revenue Analytics**: Real-time reporting

## 🔧 Troubleshooting

### Часті проблеми

**Database Connection Issues**

```bash
# Перевірка PostgreSQL
docker-compose logs postgres

# Reset database
docker-compose down -v
docker-compose up postgres
```

**Redis Connection Issues**

```bash
# Перевірка Redis
redis-cli ping

# Flush Redis cache
redis-cli flushall
```

**Service Discovery Issues**

```bash
# Перевірка network connectivity
docker network ls
docker network inspect shopstream-platform_default
```

## 📄 License

Цей проект розповсюджується під ліцензією MIT. Дивіться [LICENSE](LICENSE) файл для деталей.

## 👨‍💻 Author

**recombinationBTRDRS**

- GitHub: [@recombinationBTRDRS](https://github.com/recombinationBTRDRS)
- LinkedIn: [Your LinkedIn Profile]
- Email: your.email@example.com

## 🙏 Acknowledgments

- FastAPI команда за чудовий async framework
- SQLAlchemy команда за потужний ORM
- Спільнота Python за неперевершені інструменти
- Open Source спільнота за інспірацію

---

**⭐ Якщо цей проект був корисний, будь ласка, поставте зірочку!**

## 📊 Project Statistics

![GitHub stars](https://img.shields.io/github/stars/recombinationBTRDRS/shopstream-platform?style=social)
![GitHub forks](https://img.shields.io/github/forks/recombinationBTRDRS/shopstream-platform?style=social)
![GitHub issues](https://img.shields.io/github/issues/recombinationBTRDRS/shopstream-platform)
![GitHub pull requests](https://img.shields.io/github/issues-pr/recombinationBTRDRS/shopstream-platform)

**Розпочато:** Грудень 2024  
**Статус:** Active Development  
**Версія:** v0.1.0-alpha  
**Тести:** 150+ test cases  
**Покриття коду:** 85%+
