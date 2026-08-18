# PgDog - Horizontal scaling for PostgreSQL

**URL:** https://pgdog.dev
**Description:** PgDog is an open-source connection pooler, load balancer, and sharding proxy for PostgreSQL.

---

## Scale Postgres n times

Connection pooler, load balancer, distributed database. One executable, deployable anywhere.

Install PgDog
Talk to us
Read the docs

### Three tools in one.

#### Real transaction mode

PgDog can share just a few Postgres connections between 100,000+ clients, without breaking Postgres features.

✓
Session state: SET commands, advisory locks and LISTEN/NOTIFY; no connection pinning.
✓
Multi-threaded and async: 50,000+ transactions/s per thread, without query length or connection limits.
✓
Prepared statements: compatible with all client drivers, with zero overhead.

#### ALB for your database

PgDog can distribute reads between replicas, detect replication lag, hardware failure, and primary failovers. Use just one endpoint for all your queries.

✓
Health checks: block out-of-date or broken replicas from serving queries.
✓
Failover detection: move write traffic to the new primary, without config changes.
✓
Read / write split: route SELECT queries to the replicas, all others to the primary. Uses the internal Postgres SQL parser for maximum compatibility.

#### Shard Postgres, without app changes

PgDog gets the sharding key directly from queries and sends them to the right shard. Queries without one are executed across all databases, in parallel.

✓
Fast OLTP: use sharded databases just like plain old Postgres, with a horizontally scalable coordinator.
✓
Fast OLAP: GROUP BY, COUNT(), AVG(), ORDER BY, MIN(), MAX(), COPY and many more ops supported out of the box. Postgres + PgDog = scatter/gather engine.
✓
Shard by anything: flexible, configuration-driven data distribution, compatible with standard Postgres data types.

#### Distributed, consistent, relational

PgDog doesn't trade speed for consistency. It maintains ACID compliance, at scale.

✓
Cross-shard transactions: write data to all shards, atomically. Any error triggers an automatic rollback, using native Postgres prepared transactions and two-phase commit.
✓
Replicated tables: not all tables need to be sharded. Store the same data on all shards and use it for fast, shard-local joins.
✓
Integer primary keys: no need to switch to UUIDs. PgDog supports monotonic, big integer primary keys, generated automatically in the proxy.
✓
Sharding key mutation: move rows between shards using only UPDATE statements.
✓
Consistent schema: DDL is automatically cross-shard. Migration tools like Alembic, ActiveRecord migrations and others work out of the box.

##### PRODUCT

Open source
Enterprise
Blog

##### DOCS

Installation
Connection pooler
Load balancer
Sharding PostgreSQL

##### SUPPORT

GitHub
Discord
Talk to us
Email

---
## Images

![PgDog](images/01_logo2.png)
![PgDog](images/02_logo2.png)
![Coinbase](images/03_brand-cb.png)
![Reducto](images/04_brand-reducto-g.png)
![Span](images/05_brand-span-g.png)
![Huntress](images/06_brand-huntress.png)
![TripStack](images/07_brand-tripstack-g.png)
![Bitstack](images/08_brand-bitstack-g.png)
