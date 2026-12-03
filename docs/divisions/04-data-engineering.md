# 04 — Data Engineering

Moving and shaping data so it can be trusted: modelling, storage engines, batch and streaming pipelines, distribution, quality and governance. The output is not a dataset, it is a contract that downstream systems can rely on.

| Subdomain | Level | Competency |
|---|---|---|
| `de.relational-modeling` | L1 Basic | Create normalised tables with keys and constraints, and explain one-to-many and many-to-many relationships. |
| `de.relational-modeling` | L2 Intermediate | Model a domain with normalisation and deliberate denormalisation, and protect correctness with constraints and transactions. |
| `de.relational-modeling` | L3 Advanced | Design schemas for evolution and multi-tenant scale, choose indexing and partitioning strategies, and reason about isolation levels. |
| `de.relational-modeling` | L4 Expert | Develop modelling methods or storage designs that resolve real scale or consistency problems, with measured outcomes. |
| `de.sql-querying` | L1 Basic | Write joins, aggregates, subqueries and window functions, and explain what a query returns. |
| `de.sql-querying` | L2 Intermediate | Read an execution plan, add the right index, and rewrite a slow query with measured before/after latency. |
| `de.sql-querying` | L3 Advanced | Design analytical schemas (star/snowflake), control cardinality and skew, and tune for warehouse-scale cost. |
| `de.sql-querying` | L4 Expert | Develop query-optimisation techniques or modelling patterns adopted across an organisation's data platform. |
| `de.storage-engines` | L1 Basic | Distinguish row vs columnar storage and choose a format (CSV, JSON, Parquet) for a task. |
| `de.storage-engines` | L2 Intermediate | Use Parquet/ORC with partitioning and compression effectively, and explain B-trees vs LSM-trees and their write amplification. |
| `de.storage-engines` | L3 Advanced | Design tiered storage and compaction strategies, reason about durability and cost, and evaluate engine choices with measurements. |
| `de.storage-engines` | L4 Expert | Create storage formats, index structures or engines with demonstrated advantages over established designs. |
| `de.pipelines-etl` | L1 Basic | Write an idempotent script that extracts, transforms and loads data on a schedule. |
| `de.pipelines-etl` | L2 Intermediate | Build a dependency-aware pipeline with retries, backfills and data-quality checks, and make reruns safe. |
| `de.pipelines-etl` | L3 Advanced | Design orchestration for many pipelines: lineage, SLAs, partial failure, and cost control; choose batch vs micro-batch deliberately. |
| `de.pipelines-etl` | L4 Expert | Define pipeline architectures or frameworks that improve reliability and developer throughput with measured evidence. |
| `de.streaming` | L1 Basic | Explain topics, partitions, offsets and at-least-once delivery, and consume a stream with a simple handler. |
| `de.streaming` | L2 Intermediate | Build an idempotent consumer with schema validation, offset management and consumer-group scaling. |
| `de.streaming` | L3 Advanced | Design exactly-once or effectively-once pipelines, handle late/out-of-order events with watermarks, and plan for replay. |
| `de.streaming` | L4 Expert | Develop streaming semantics or tooling that solve real ordering/duplication problems at scale, with measured results. |
| `de.distributed-data` | L1 Basic | Explain replication, partitioning and the CAP trade-off in concrete terms. |
| `de.distributed-data` | L2 Intermediate | Operate a replicated store, reason about quorum reads/writes and conflict resolution, and test failover. |
| `de.distributed-data` | L3 Advanced | Design for consistency, partition tolerance and multi-region latency; diagnose split-brain and stale-read incidents. |
| `de.distributed-data` | L4 Expert | Propose consensus, replication or sharding designs, or publish an evaluation that changes how systems are built. |
| `de.data-quality-governance` | L1 Basic | Define freshness, completeness and uniqueness checks, and fail a pipeline when they break. |
| `de.data-quality-governance` | L2 Intermediate | Instrument pipeline tests and lineage, classify sensitive data, and apply retention and access policy. |
| `de.data-quality-governance` | L3 Advanced | Design organisation-wide quality contracts, incident response for bad data, and privacy-preserving access controls. |
| `de.data-quality-governance` | L4 Expert | Develop governance or quality frameworks adopted beyond one company, with auditable evidence. |
| `de.analytics-modeling` | L1 Basic | Write correct aggregations and distinguish additive, semi-additive and non-additive measures. |
| `de.analytics-modeling` | L2 Intermediate | Design a star schema and a metric layer with tested definitions, and reconcile dashboards against source data. |
| `de.analytics-modeling` | L3 Advanced | Design experiment analysis and cohort/retention models, handle seasonality, and prevent metric drift across teams. |
| `de.analytics-modeling` | L4 Expert | Define measurement frameworks or causal methods that change decisions, with defensible statistical evidence. |

## Prerequisites and sources

### Relational Modelling (`de.relational-modeling`)

- **Prerequisites:** `cs.data-structures`
- **Source (textbook):** Database Design and Relational Theory (Date)
- **Source (documentation):** [PostgreSQL documentation — data model and concurrency](https://www.postgresql.org/docs/current/)

### SQL and Analytical Querying (`de.sql-querying`)

- **Prerequisites:** `de.relational-modeling`
- **Source (textbook):** SQL Performance Explained (Winand)
- **Source (documentation):** [PostgreSQL documentation — query planning](https://www.postgresql.org/docs/current/using-explain.html)

### Storage Engines and File Formats (`de.storage-engines`)

- **Prerequisites:** `de.relational-modeling`, `sys.linux-administration`
- **Source (textbook):** Designing Data-Intensive Applications (Kleppmann) — storage chapters
- **Source (documentation):** [Apache Parquet documentation](https://parquet.apache.org/docs/)

### Batch Pipelines and Orchestration (`de.pipelines-etl`)

- **Prerequisites:** `de.sql-querying`
- **Source (textbook):** Fundamentals of Data Engineering (Reis, Housley)
- **Source (documentation):** [Apache Airflow documentation](https://airflow.apache.org/docs/)

### Streaming and Event Processing (`de.streaming`)

- **Prerequisites:** `de.pipelines-etl`, `cs.concurrency`
- **Source (textbook):** Designing Data-Intensive Applications (Kleppmann) — stream processing
- **Source (documentation):** [Apache Kafka documentation](https://kafka.apache.org/documentation/)

### Distributed Data Systems (`de.distributed-data`)

- **Prerequisites:** `de.storage-engines`, `sys.networking`
- **Source (textbook):** Designing Data-Intensive Applications (Kleppmann)
- **Source (paper):** Raft paper — In Search of an Understandable Consensus Algorithm

### Data Quality and Governance (`de.data-quality-governance`)

- **Prerequisites:** `de.pipelines-etl`, `se.application-security`
- **Source (textbook):** Data Quality: The Accuracy Dimension (Olson)
- **Source (regulation):** GDPR and India DPDP Act — data-handling obligations

### Analytics Modelling and Metrics (`de.analytics-modeling`)

- **Prerequisites:** `de.sql-querying`, `res.statistics`
- **Source (textbook):** The Data Warehouse Toolkit (Kimball, Ross)
- **Source (textbook):** Trustworthy Online Controlled Experiments (Kohavi, Tang, Xu)
