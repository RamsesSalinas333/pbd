# Database projects · D'tailing Auto

Semester 2027-1 · 3IBV1 · Ingenieria en Inteligencia Artificial (IIA) · IPN · ESCOM

<p align="center">
  <a href="#partial-1"><img alt="See Partial 1" src="https://img.shields.io/badge/Partial%201-6F1D46?style=for-the-badge"></a>
  <a href="#partial-2"><img alt="See Partial 2" src="https://img.shields.io/badge/Partial%202-6F1D46?style=for-the-badge"></a>
  <a href="#partial-3"><img alt="See Partial 3" src="https://img.shields.io/badge/Partial%203-6F1D46?style=for-the-badge"></a>
</p>

**D'tailing Auto diagrams** · [EER](propio/docs/eer.png) · [Relational model](propio/docs/schema.png) · [Notation and editable files](propio/README.md#database-diagrams)

Two projects, three assessment periods. D'tailing Auto manages customer appointments and service orders for an auto-detailing shop, from vehicle intake to technician assignment and supply usage. Sismos is a seismic data warehouse project analyzing historical earthquake records, spatial dimensions, and relational queries.

| Team member | GitHub | Contribution |
| --- | --- | --- |
| Molina Zavaleta Angie Lalaine · 2024340322 | [@angiezains](https://github.com/angiezains) | Citation scheme, ER/EER diagrams, DDL schema, Sismos repository clone |
| Salinas Garcia Hugo Ramses · 2026630341 | [@RamsesSalinas333](https://github.com/RamsesSalinas333) | Relational algebra, normal forms and domain checks, web application and Render deployment |

Team pull request: Pending PR URL (to be linked once opened). Each member must submit its URL individually in Classroom.

## Partial 1.

| Project | Evidence |
| --- | --- |
| [Original project · D'tailing Auto](propio/README.md#partial-1) | Problem, ER, EER, relational mapping and public landing page |
| [Assigned project · Sismos](principal/README.md#partial-1) | Original reading, revision, local checkout and data |

### Gallery · Partial 1

| Original project · D'tailing Auto | Assigned project · Sismos |
| --- | --- |
| [![ER](propio/docs/img/parcial-1/01-er.png)](propio/docs/img/parcial-1/01-er.png)<br>ER · Entities and relationships for appointment and shop management | [![Paper](principal/docs/img/parcial-1/01-articulo-original.png)](principal/docs/img/parcial-1/01-articulo-original.png)<br>Paper · title, authors and DOI |
| [![EER](propio/docs/eer.png)](propio/docs/eer.png)<br>EER · two specializations | [![Upstream](principal/docs/img/parcial-1/02-repositorio-revision.png)](principal/docs/img/parcial-1/02-repositorio-revision.png)<br>Upstream · reviewed commit |
| [![Relational](propio/docs/schema.png)](propio/docs/schema.png)<br>Relational model · keys and cardinalities | [![Checkout](principal/docs/img/parcial-1/03-carpeta-descargada.png)](principal/docs/img/parcial-1/03-carpeta-descargada.png)<br>Local checkout · cloned by Angie Lalaine Molina Zavaleta |
| [![Landing](propio/docs/img/parcial-1/04-landing-publica.png)](propio/docs/img/parcial-1/04-landing-publica.png)<br>Public landing page (`https://ramsessalinas333.github.io/base-de-datow-web/`) | [![Data](principal/docs/img/parcial-1/04-fuente-datos-esquema.png)](principal/docs/img/parcial-1/04-fuente-datos-esquema.png)<br>Data or schema view |

## Partial 2

| Project | Evidence |
| --- | --- |
| [Original project · D'tailing Auto](propio/README.md#partial-2) | Public registration, matching SQL, normalization and [deployment architecture](propio/README.md#deployment-architecture) |
| [Assigned project · Sismos](principal/README.md#partial-2) | Updated paper, clone evidence, three SQL and RelaX comparisons, normal forms and proposals |

### Gallery · Partial 2

| Original project · D'tailing Auto | Assigned project · Sismos |
| --- | --- |
| [![Public page](propio/docs/img/parcial-2/01-app-entrada.png)](propio/docs/img/parcial-2/01-app-entrada.png)<br>Public page opened | [![Updated paper](principal/docs/img/parcial-2/01-articulo-actualizado.png)](principal/docs/img/parcial-2/01-articulo-actualizado.png)<br>Updated manuscript |
| [![Registration](propio/docs/img/parcial-2/02-app-registro.png)](propio/docs/img/parcial-2/02-app-registro.png)<br>Registration completed | [![Clone](principal/docs/img/parcial-2/clon-angiezains.png)](principal/docs/img/parcial-2/clon-angiezains.png)<br>@angiezains · local checkout |
| [![Backend](propio/docs/img/parcial-2/03-backend-sgbd.png)](propio/docs/img/parcial-2/03-backend-sgbd.png)<br>Backend–database connection (local port 5050 / Render) | [![Normalization](principal/docs/img/parcial-2/modelo-o-normalizacion.png)](principal/docs/img/parcial-2/modelo-o-normalizacion.png)<br>Dimension analysis (Star schema / 3NF dimensions) |
| [![Select](propio/docs/img/parcial-2/04-select-registro.png)](propio/docs/img/parcial-2/04-select-registro.png)<br>Stored record · test appointment ID | [![Q1](principal/docs/img/parcial-2/consulta-01.png)](principal/docs/img/parcial-2/consulta-01.png)<br>Q1 · Selection and projection of high-magnitude events ($\sigma, \pi$) |
| [![RelaX](propio/docs/img/parcial-2/relax.png)](propio/docs/img/parcial-2/relax.png)<br>RelaX · Appointment and customer join query | [![Q2](principal/docs/img/parcial-2/consulta-02.png)](principal/docs/img/parcial-2/consulta-02.png)<br>Q2 · Natural join between events and seismic regions ($\bowtie$) |
|  | [![Q3](principal/docs/img/parcial-2/consulta-03.png)](principal/docs/img/parcial-2/consulta-03.png)<br>Q3 · Aggregation of seismic events by depth/region ($\gamma$) |

## Partial 3

### Original project · D'tailing Auto

The final system manages customer appointments, vehicle profiles, service packages, and order statuses through a web interface hosted on Render (tested locally on port 5050). The public test creates a customer appointment record verifiable directly in the relational database.

<p>
<a href="propio/README.md#partial-3"><img alt="Project details" src="https://img.shields.io/badge/Project%20details-6F1D46?style=for-the-badge"></a>
<a href="https://github.com/RamsesSalinas333/base-de-datow-web"><img alt="Source code" src="https://img.shields.io/badge/Source%20code-116466?style=for-the-badge"></a>
<a href="https://ramsessalinas333.github.io/base-de-datow-web/"><img alt="Public application" src="https://img.shields.io/badge/Public%20application-116466?style=for-the-badge"></a>
</p>

[Team contributions](propio/README.md#contributions-and-credits)

#### Demo video

Pending YouTube demo link (timestamps: `00:00` D'tailing Auto overview, `01:30` Appointment creation & SQL verification).

### Assigned project · Sismos

The implemented improvements add data integrity constraints and query indexing on spatial/temporal seismic dimensions. Verification was performed by comparing execution plans and automated test queries before and after schema updates.

<p>
<a href="principal/README.md#partial-3"><img alt="Project details" src="https://img.shields.io/badge/Project%20details-6F1D46?style=for-the-badge"></a>
<a href="https://github.com/angiezains"><img alt="Fork" src="https://img.shields.io/badge/Fork-116466?style=for-the-badge"></a>
<a href="principal/README.md#evidence-for-partial-3"><img alt="Verification" src="https://img.shields.io/badge/Verification-116466?style=for-the-badge"></a>
</p>

[Team contributions](principal/README.md#contributions-and-credits) · [Before and after](principal/README.md#evidence-for-partial-3)

#### Demo video

Pending YouTube demo link (timestamps: `03:00` Sismos relational algebra & improvements verification).

### Gallery · Partial 3

| Original project · D'tailing Auto | Assigned project · Sismos |
| --- | --- |
| [![Access](propio/docs/img/parcial-3/01-acceso.png)](propio/docs/img/parcial-3/01-acceso.png)<br>Public access | [![Before](principal/docs/img/parcial-3/mejora-01-antes.png)](principal/docs/img/parcial-3/mejora-01-antes.png)<br>Improvement 1 · before |
| [![Main](propio/docs/img/parcial-3/02-operacion.png)](propio/docs/img/parcial-3/02-operacion.png)<br>Main operation | [![After](principal/docs/img/parcial-3/mejora-01.png)](principal/docs/img/parcial-3/mejora-01.png)<br>Improvement 1 · after |
| [![Data](propio/docs/img/parcial-3/03-datos.png)](propio/docs/img/parcial-3/03-datos.png)<br>Stored data | [![Imp2](principal/docs/img/parcial-3/mejora-02.png)](principal/docs/img/parcial-3/mejora-02.png)<br>Improvement 2 · before and after |
| [![Feature](propio/docs/img/parcial-3/04-funcion.png)](propio/docs/img/parcial-3/04-funcion.png)<br>Another feature | [![Tests](principal/docs/img/parcial-3/pruebas.png)](principal/docs/img/parcial-3/pruebas.png)<br>Automated verification |
| [![Validation](propio/docs/img/parcial-3/05-validacion.png)](propio/docs/img/parcial-3/05-validacion.png)<br>Validation or representative result |  |
