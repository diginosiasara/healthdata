-- =====================================================================
-- HealthData Intelligence - 01_organizacion.sql
-- Catalogo maestro de organizacion asistencial y capitulos CIE-10-ES
--
-- ESTADO: BORRADOR SIN PROBAR EN ORACLE (no hay instancia disponible en el
--         entorno de trabajo). Revisar y ejecutar primero en HDIDEMO.
-- Compatibilidad objetivo: Oracle 12c o superior (IDENTITY). Identificadores
-- de 30 caracteres o menos por compatibilidad.
-- Convencion: ver documentacion/03_catalogo_maestro_organizacion.md
--   Esquemas por entorno: HDIPROD, HDIDEMO, HDITRAIN
--   Tablas: HDI_<DOMINIO>_<ENTIDAD>   (ORG = organizacion, COD = clasificaciones)
-- =====================================================================

-- ---------------------------------------------------------------------
-- Niveles asistenciales (Atencion Primaria / Atencion Especializada)
-- ---------------------------------------------------------------------
CREATE TABLE hdi_org_niveles (
    id            NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    codigo        VARCHAR2(10)  NOT NULL,
    nombre        VARCHAR2(120) NOT NULL,
    creado_en     TIMESTAMP     DEFAULT SYSTIMESTAMP NOT NULL,
    creado_por    VARCHAR2(128) DEFAULT SYS_CONTEXT('USERENV','SESSION_USER') NOT NULL,
    CONSTRAINT hdi_org_niv_cod_uk UNIQUE (codigo)
);

-- ---------------------------------------------------------------------
-- Departamentos. La especialidad responde a "quien atiende"; la
-- clasificacion CIE responde a "que se registra". No se mezclan.
-- ---------------------------------------------------------------------
CREATE TABLE hdi_org_departamentos (
    id            NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    codigo        VARCHAR2(20)  NOT NULL,
    nivel_id      NUMBER        NOT NULL,
    categoria     VARCHAR2(30)  NOT NULL,
    nombre        VARCHAR2(160) NOT NULL,
    origen        VARCHAR2(60)  NOT NULL,
    estado        VARCHAR2(30)  DEFAULT 'propuesto' NOT NULL,
    activo        CHAR(1)       DEFAULT 'S' NOT NULL,
    notas         VARCHAR2(400),
    creado_en     TIMESTAMP     DEFAULT SYSTIMESTAMP NOT NULL,
    creado_por    VARCHAR2(128) DEFAULT SYS_CONTEXT('USERENV','SESSION_USER') NOT NULL,
    CONSTRAINT hdi_org_dep_cod_uk UNIQUE (codigo),
    CONSTRAINT hdi_org_dep_niv_fk FOREIGN KEY (nivel_id) REFERENCES hdi_org_niveles (id),
    CONSTRAINT hdi_org_dep_cat_ck CHECK (categoria IN
        ('primaria','medica','quirurgica','diagnostica','terapeutica_soporte')),
    CONSTRAINT hdi_org_dep_est_ck CHECK (estado IN
        ('propuesto','pendiente_confirmacion','confirmado','baja')),
    CONSTRAINT hdi_org_dep_act_ck CHECK (activo IN ('S','N'))
);
CREATE INDEX hdi_org_dep_niv_ix ON hdi_org_departamentos (nivel_id);

-- ---------------------------------------------------------------------
-- Unidades / subespecialidades dependientes de un departamento
-- ---------------------------------------------------------------------
CREATE TABLE hdi_org_unidades (
    id               NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    codigo           VARCHAR2(30)  NOT NULL,
    departamento_id  NUMBER        NOT NULL,
    nombre           VARCHAR2(160) NOT NULL,
    origen           VARCHAR2(60)  NOT NULL,
    estado           VARCHAR2(30)  DEFAULT 'propuesto' NOT NULL,
    activo           CHAR(1)       DEFAULT 'S' NOT NULL,
    notas            VARCHAR2(400),
    creado_en        TIMESTAMP     DEFAULT SYSTIMESTAMP NOT NULL,
    creado_por       VARCHAR2(128) DEFAULT SYS_CONTEXT('USERENV','SESSION_USER') NOT NULL,
    CONSTRAINT hdi_org_uni_cod_uk UNIQUE (codigo),
    CONSTRAINT hdi_org_uni_dep_fk FOREIGN KEY (departamento_id) REFERENCES hdi_org_departamentos (id),
    CONSTRAINT hdi_org_uni_est_ck CHECK (estado IN
        ('propuesto','pendiente_confirmacion','confirmado','baja')),
    CONSTRAINT hdi_org_uni_act_ck CHECK (activo IN ('S','N'))
);
CREATE INDEX hdi_org_uni_dep_ix ON hdi_org_unidades (departamento_id);

-- ---------------------------------------------------------------------
-- Clasificaciones y versiones (evita mezclar ediciones, hallazgo B-01)
-- ---------------------------------------------------------------------
CREATE TABLE hdi_cod_clasificaciones (
    id            NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    codigo        VARCHAR2(30)  NOT NULL,
    nombre        VARCHAR2(200) NOT NULL,
    tipo          VARCHAR2(20)  NOT NULL,
    edicion       VARCHAR2(60)  NOT NULL,
    vigente       CHAR(1)       DEFAULT 'S' NOT NULL,
    creado_en     TIMESTAMP     DEFAULT SYSTIMESTAMP NOT NULL,
    CONSTRAINT hdi_cod_cla_cod_uk UNIQUE (codigo, edicion),
    CONSTRAINT hdi_cod_cla_tip_ck CHECK (tipo IN ('diagnosticos','procedimientos','otra')),
    CONSTRAINT hdi_cod_cla_vig_ck CHECK (vigente IN ('S','N'))
);

CREATE TABLE hdi_cod_cie10_capitulos (
    id                NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    clasificacion_id  NUMBER        NOT NULL,
    capitulo          NUMBER(2)     NOT NULL,
    titulo_oficial    VARCHAR2(300) NOT NULL,
    rango_desde       VARCHAR2(5)   NOT NULL,
    rango_hasta       VARCHAR2(5)   NOT NULL,
    nota_transversal  VARCHAR2(300),
    CONSTRAINT hdi_cod_cap_uk  UNIQUE (clasificacion_id, capitulo),
    CONSTRAINT hdi_cod_cap_cla_fk FOREIGN KEY (clasificacion_id) REFERENCES hdi_cod_clasificaciones (id),
    CONSTRAINT hdi_cod_cap_num_ck CHECK (capitulo BETWEEN 1 AND 22)
);

-- ---------------------------------------------------------------------
-- Relacion departamento <-> capitulo. ORIENTATIVA: el departamento real
-- de un episodio lo determina el servicio responsable, no el codigo.
-- ---------------------------------------------------------------------
CREATE TABLE hdi_org_departamento_capitulo (
    departamento_id  NUMBER       NOT NULL,
    capitulo_id      NUMBER       NOT NULL,
    tipo_relacion    VARCHAR2(20) DEFAULT 'orientativa' NOT NULL,
    origen           VARCHAR2(60) NOT NULL,
    creado_en        TIMESTAMP    DEFAULT SYSTIMESTAMP NOT NULL,
    CONSTRAINT hdi_org_depcap_pk PRIMARY KEY (departamento_id, capitulo_id),
    CONSTRAINT hdi_org_depcap_dep_fk FOREIGN KEY (departamento_id) REFERENCES hdi_org_departamentos (id),
    CONSTRAINT hdi_org_depcap_cap_fk FOREIGN KEY (capitulo_id) REFERENCES hdi_cod_cie10_capitulos (id),
    CONSTRAINT hdi_org_depcap_tip_ck CHECK (tipo_relacion IN ('principal','secundaria','orientativa'))
);
CREATE INDEX hdi_org_depcap_cap_ix ON hdi_org_departamento_capitulo (capitulo_id);

-- Pendiente de modelar (ver documento maestro): centros, consultas/agendas,
-- profesionales, episodios, diagnosticos, procedimientos.
