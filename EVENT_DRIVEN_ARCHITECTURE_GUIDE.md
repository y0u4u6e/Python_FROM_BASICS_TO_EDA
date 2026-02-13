# Руководство по изучению Event-Driven Architecture (EDA)

## Иерархия изучения: от основ к продвинутым темам

---

## 📚 Уровень 1: Фундаментальные концепции

### 1.1. Основы событийной архитектуры
- **Что такое Event-Driven Architecture (EDA)**
  - Определение и основные принципы
  - Преимущества и недостатки
  - Когда использовать EDA vs традиционные подходы
  
- **Ключевые концепции**
  - Событие (Event) как факт произошедшего действия
  - Издатель (Publisher) и подписчик (Subscriber)
  - Разделение ответственности через события
  - Слабая связанность (Loose Coupling)

### 1.2. Паттерны проектирования (Design Patterns)
- **Observer Pattern (Наблюдатель)**
  - Классический паттерн Observer
  - Реализация в Python
  - Отличия от Event Bus
  
- **Publisher-Subscriber Pattern**
  - Разница между Observer и Pub-Sub
  - Асинхронная vs синхронная обработка
  - Топики и маршрутизация событий

- **Event Sourcing**
  - Хранение состояния как последовательности событий
  - Восстановление состояния из событий
  - CQRS (Command Query Responsibility Segregation)

---

## 🔧 Уровень 2: Реализация в коде

### 2.1. Базовые реализации Event Bus
- **In-Process Event Bus (как в примере)**
  - Синхронная обработка событий
  - Регистрация обработчиков
  - Типобезопасность с TypeVar
  
- **Асинхронная обработка**
  - Использование `asyncio` в Python
  - Очереди событий (`asyncio.Queue`)
  - Параллельная обработка обработчиков

### 2.2. Структура событий
- **Типизация событий**
  - Базовые классы событий
  - Использование `@dataclass` и `frozen=True`
  - Версионирование событий
  
- **Payload и метаданные**
  - Структура полезной нагрузки
  - Метаданные событий (timestamp, source, correlation_id)
  - Сериализация/десериализация

### 2.3. Обработка ошибок
- **Стратегии обработки ошибок**
  - Retry механизмы
  - Dead Letter Queue (DLQ)
  - Circuit Breaker паттерн
  - Логирование и мониторинг

---

## 🏗️ Уровень 3: Архитектурные паттерны

### 3.1. Модульная архитектура
- **Модульный монолит**
  - Разделение на домены
  - Коммуникация через события
  - Миграция к микросервисам
  
- **Микросервисная архитектура**
  - События между сервисами
  - Eventual Consistency
  - Saga Pattern для распределенных транзакций

### 3.2. Паттерны обработки событий
- **Event Choreography**
  - Децентрализованная координация
  - Каждый сервис знает только о своих событиях
  
- **Event Orchestration**
  - Централизованный оркестратор
  - Workflow Engine
  - Примеры: Temporal, Conductor

### 3.3. Интеграционные паттерны
- **Message Broker Patterns**
  - Point-to-Point messaging
  - Publish-Subscribe messaging
  - Request-Reply pattern
  
- **Event Streaming**
  - Потоковая обработка событий
  - Окна времени (time windows)
  - Агрегация событий

---

## 🚀 Уровень 4: Технологии и инструменты

### 4.1. Python библиотеки и фреймворки

#### Легковесные решения
- **PyDispatcher** - простая реализация событийной системы
- **Events** - минималистичная библиотека для событий
- **python-dispatch** - реализация паттерна Observer

#### Производственные решения
- **Celery** - распределенная очередь задач
  - RabbitMQ, Redis как брокеры
  - Задачи как события
  
- **RQ (Redis Queue)** - простая очередь на Redis
- **APScheduler** - планировщик задач с событиями

#### Асинхронные фреймворки
- **FastAPI + Background Tasks** - веб-фреймворк с фоновыми задачами
- **Sanic** - асинхронный веб-фреймворк
- **Tornado** - асинхронный веб-фреймворк

### 4.2. Message Brokers (Брокеры сообщений)

#### Легковесные
- **Redis Pub/Sub** - простой pub-sub механизм
- **Redis Streams** - потоковая обработка событий
- **ZeroMQ** - библиотека для обмена сообщениями

#### Производственные
- **RabbitMQ**
  - Exchanges и Queues
  - Routing keys
  - Dead Letter Exchanges
  - Durability и Persistence
  
- **Apache Kafka**
  - Топики и партиции
  - Consumer Groups
  - Offset management
  - Schema Registry (Avro, Protobuf)
  
- **Apache Pulsar**
  - Мультитенантность
  - Географическая репликация
  - Tiered Storage

- **NATS**
  - Легковесный и быстрый
  - NATS Streaming (JetStream)
  - Clustering

- **Amazon SQS / SNS**
  - Управляемые сервисы AWS
  - FIFO очереди
  - Dead Letter Queues

- **Azure Service Bus**
  - Topics и Subscriptions
  - Sessions
  - Dead Letter Queue

- **Google Cloud Pub/Sub**
  - Управляемый сервис GCP
  - At-least-once delivery
  - Ordering keys

### 4.3. Event Streaming платформы
- **Apache Kafka Streams** - библиотека для потоковой обработки
- **Apache Flink** - распределенная обработка потоков данных
- **Apache Spark Streaming** - потоковая обработка больших данных
- **Kafka Connect** - интеграция с внешними системами

### 4.4. Python клиенты для брокеров

#### RabbitMQ
- **pika** - официальный клиент RabbitMQ
- **aio-pika** - асинхронный клиент
- **kombu** - высокоуровневая библиотека (используется в Celery)

#### Kafka
- **confluent-kafka-python** - официальный клиент Confluent
- **kafka-python** - чистый Python клиент
- **aiokafka** - асинхронный клиент

#### Redis
- **redis** - официальный клиент Redis
- **redis-py** - стандартный Python клиент
- **hiredis** - быстрый парсер протокола Redis

---

## 🎯 Уровень 5: Практические сценарии

### 5.1. Типичные use cases
- **E-commerce**
  - Обработка заказов
  - Уведомления клиентам
  - Обновление инвентаря
  - Аналитика продаж
  
- **Ticketing системы** (как в примере)
  - Создание заявок
  - Управление статусами
  - Уведомления
  - Эскалация
  
- **IoT системы**
  - Обработка данных с датчиков
  - Агрегация метрик
  - Алерты и уведомления
  
- **Логирование и аудит**
  - Централизованное логирование
  - Аудит действий пользователей
  - Аналитика событий

### 5.2. Интеграция с базами данных
- **Event Store** - специализированные БД для событий
  - EventStore DB
  - Apache Kafka как Event Store
  
- **Outbox Pattern**
  - Гарантия доставки событий
  - Транзакционная публикация
  - Polling publisher

- **CDC (Change Data Capture)**
  - Debezium
  - AWS DMS
  - Kafka Connect с JDBC

---

## 🔍 Уровень 6: Продвинутые темы

### 6.1. Гарантии доставки
- **At-most-once** - событие может быть потеряно
- **At-least-once** - событие может быть доставлено несколько раз
- **Exactly-once** - событие доставляется ровно один раз
- **Idempotency** - обработка дубликатов

### 6.2. Порядок событий
- **Ordering guarantees**
  - Per-partition ordering (Kafka)
  - Global ordering
  - Causal ordering
  
- **Watermarks и временные метки**
  - Event time vs Processing time
  - Late events handling

### 6.3. Масштабирование
- **Горизонтальное масштабирование**
  - Consumer Groups
  - Partitioning стратегии
  - Load balancing
  
- **Производительность**
  - Batch processing
  - Backpressure handling
  - Throttling

### 6.4. Мониторинг и отладка
- **Observability**
  - Distributed tracing (Jaeger, Zipkin)
  - Metrics (Prometheus, Grafana)
  - Logging (ELK Stack, Loki)
  
- **Отладка событийной системы**
  - Event replay
  - Dead letter queue анализ
  - Correlation IDs

### 6.5. Тестирование
- **Unit тестирование**
  - Мокирование Event Bus
  - Тестирование обработчиков
  
- **Integration тестирование**
  - Тестовые брокеры (Testcontainers)
  - Event replay для тестов
  
- **Contract testing**
  - Pact testing
  - Schema evolution testing

---

## 📖 Рекомендуемые ресурсы для изучения

### Книги
1. **"Building Event-Driven Microservices"** - Adam Bellemare
2. **"Designing Event-Driven Systems"** - Ben Stopford
3. **"Enterprise Integration Patterns"** - Gregor Hohpe, Bobby Woolf
4. **"Microservices Patterns"** - Chris Richardson
5. **"Event Sourcing"** - Greg Young

### Онлайн курсы
- **Kafka Fundamentals** (Confluent)
- **RabbitMQ Tutorials** (RabbitMQ official)
- **Event-Driven Architecture** (Pluralsight, Udemy)

### Документация
- **Apache Kafka Documentation**
- **RabbitMQ Tutorials**
- **Redis Pub/Sub Guide**
- **AWS Event-Driven Architecture Best Practices**

### Практические проекты для изучения
1. Реализовать простой Event Bus с нуля
2. Интегрировать RabbitMQ в существующее приложение
3. Построить систему на Kafka с несколькими сервисами
4. Реализовать Event Sourcing для доменной модели
5. Создать распределенную систему с гарантиями доставки

---

## 🗺️ Путь обучения (Roadmap)

### Неделя 1-2: Основы
- Изучить Observer и Pub-Sub паттерны
- Реализовать простой Event Bus
- Понять разницу между синхронной и асинхронной обработкой

### Неделя 3-4: Практика в Python
- Изучить `asyncio` для асинхронных событий
- Интегрировать Redis Pub/Sub
- Реализовать обработку ошибок и retry логику

### Неделя 5-6: Message Brokers
- Изучить RabbitMQ (exchanges, queues, routing)
- Изучить Apache Kafka (topics, partitions, consumers)
- Сравнить подходы и выбрать подходящий

### Неделя 7-8: Производственные паттерны
- Реализовать Outbox Pattern
- Изучить Event Sourcing
- Понять CQRS и его применение

### Неделя 9-10: Продвинутые темы
- Гарантии доставки и идемпотентность
- Мониторинг и observability
- Тестирование событийных систем

---

## 💡 Ключевые принципы для запоминания

1. **События = Факты** - события описывают то, что уже произошло
2. **Слабая связанность** - модули не знают друг о друге напрямую
3. **Eventual Consistency** - данные могут быть временно несогласованными
4. **Idempotency** - обработчики должны быть идемпотентными
5. **Масштабируемость** - события позволяют горизонтально масштабировать систему
6. **Отказоустойчивость** - события могут быть обработаны позже при сбоях

---

## 🔗 Связанные концепции для изучения

- **Domain-Driven Design (DDD)** - проектирование доменных моделей
- **CQRS** - разделение команд и запросов
- **Microservices** - архитектура микросервисов
- **Distributed Systems** - распределенные системы
- **CAP Theorem** - Consistency, Availability, Partition tolerance
- **ACID vs BASE** - транзакционные гарантии

---

*Документ создан для изучения Event-Driven Architecture на основе примера из `main.py`*
