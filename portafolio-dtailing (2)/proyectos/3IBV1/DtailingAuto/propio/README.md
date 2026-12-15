# D'tailing Auto

Original project · Semester 2027-1 · [Back to portfolio](../README.md)

## Partial 1

**Problem.** Managing the customer appointments of an auto-detailing shop and keeping track of the services performed on each vehicle, by which technician and with which supplies. **Who it serves.** Shop staff and their customers. **Scope.** Customers and vehicles, appointments, service orders with one technician per service line, and supply usage per order.

| Item | Evidence |
| --- | --- |
| ER | [01-er.png](docs/img/parcial-1/01-er.png) |
| EER | [eer.png](docs/eer.png) |
| Relational model | [schema.png](docs/schema.png) · DDL [sql/01-schema.sql](sql/01-schema.sql) |
| Landing page | https://ramsessalinas333.github.io/base-de-datow-web/ |
| EER → relational traceability | [eer-to-relational.md](docs/eer-to-relational.md) |

### Database diagrams

Notation: (min,max) cardinalities next to each entity, `d` = disjoint specialization, double line = total, double rectangle = weak entity. Editable files: PENDIENTE link (draw.io or equivalent).

## Partial 2

1. **Public application.** Backend: FastAPI (Python) web service `detailing-auto-api`, Docker runtime on Render (Oregon). Database: PostgreSQL `dtailing_bd`, administered with pgAdmin 4. Public API URL: PENDIENTE. Test record `PENDIENTE key` sent from outside the local network and verified with `SELECT ... WHERE <same key>`: see `docs/img/parcial-2/04-select-registro.png`.
2. **Normalization.** Decision: PENDIENTE. Dependencies, candidate keys, 3NF justification and BCNF check: PENDIENTE link.
3. **RelaX vs SQL.** Query: PENDIENTE. Same result in both: `docs/img/parcial-2/relax.png`.

### Deployment architecture

[![Architecture diagram](docs/architecture.png)](docs/architecture.png)

Browser → website → backend/API → DBMS. The landing page is served by GitHub Pages (https://ramsessalinas333.github.io/base-de-datow-web/) and its form calls the FastAPI service hosted on Render (Docker), which connects to PostgreSQL with psycopg using a connection string from environment variables. pgAdmin 4 runs locally on port 5050 for administration. Diagram: [architecture.png](docs/architecture.png). Internet traffic enters through GitHub Pages (landing page) and the Render web service (application). PENDIENTE: Python and PostgreSQL versions, to complete the boxes marked in the diagram.

## Partial 3

PENDIENTE: final version, public URL, how to reproduce (commands, no credentials; use `.env.example`), and what the five screenshots show.

## Contributions and credits

| Member | Contribution | Evidence |
| --- | --- | --- |
| Molina Zavaleta Angie Lalaine | Appointment scheme, ER and EER diagrams, DDL | [@angiezains](https://github.com/angiezains) |
| Salinas Garcia Hugo Ramses | Relational algebra, normal forms, domain checks and application | [@RamsesSalinas333](https://github.com/RamsesSalinas333) |

Third-party sources: PENDIENTE. Generative AI assistance: PENDIENTE.
