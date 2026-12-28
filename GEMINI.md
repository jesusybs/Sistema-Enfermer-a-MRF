# Reglas del Proyecto — Centro Médico Padre Vicente (Fundación Mi Rincón Favorito - MRF)

Este proyecto corresponde al sistema clínico **`M01_SistemaClinica_Jesus`** para **Centro Médico Padre Vicente — Fundación Mi Rincón Favorito (MRF)**. Toda interfaz, documento, diagrama, HTML o especificación de FileMaker generada en este workspace debe respetar estrictamente las siguientes reglas:

## 1. Tipografías Oficiales
- **Títulos y encabezados:** `Dispatch Condensed Bold`
- **Contenido, etiquetas y cuerpo de texto:** `Quicksand`

## 2. Paleta de Colores Oficial (MRF)
Usar exclusivamente los colores de la paleta institucional (`Paleta.svg`):

- **Neutros:**
  - Negro 100% (`Pantone P Black C 100%`): `#1A171B`
  - Gris 70% (`Pantone P Black C 70%`): `#707173`
  - Gris 50% (`Pantone P Black C 50%`): `#9B9C9D`
  - Gris 34% (`Pantone P Black C 34%`): `#BDBEC0`
  - Blanco (`Pantone White C`): `#FFFFFF`
- **Verdes:**
  - Verde institucional (`Pantone 362 C`): `#6B9C39`
  - Verde acción / botón positivo (`Pantone P 148-8 C`): `#1EA12D`
  - Verde lima (`Pantone 376 C`): `#A2BD30`
  - Verdes claros / apoyo: `#A8C254`, `#83B25D`, `#A5C684`
- **Azules:**
  - Azul institucional oscuro (`Pantone 7687 C`): `#2D4488`
  - Azul medio (`Pantone 299 C`): `#4D9ED5`
  - Azul claro (`Pantone 299 C 70%`): `#87B9E2`
- **Rojos y Rosas (Alertas / Badges):**
  - Rojo principal (`Pantone 7620 C`): `#BE2B1F`
  - Rojo intenso (`Pantone 199 C`): `#BB0034`
  - Rojo 90%: `#C53745`
  - Rosa / Fucsia (`Pantone P 62-7 C`): `#E5335B`, `#ED7E87`
- **Naranjas / Corales:**
  - `#E95E3E`, `#E14643`, `#E8595A`, `#F19471`
- **Amarillos:**
  - `#EDC242` (`Pantone 123 C`), `#F8DC24` (`Pantone 3945 C 80%`)
- **Morado:**
  - `#9876A3` (`Pantone 7440 C`)

## 3. Nomenclatura Claris FileMaker (`M01_SistemaClinica_Jesus`)
- **Regla general:** Nunca usar espacios ni acentos/tildes en nombres de tablas, campos, ocurrencias de tabla (TOs) ni scripts. Todos los campos y tablas deben incluir **comentarios descriptivos**.
- **Tablas Base:** En MAYÚSCULAS, plural cuando corresponda (`SESION`, `PACIENTES`, `COMPROMISOS`, `ADULTOS`, `ADMISIONES`, `ATENCIONES`, `ALERGIAS`, `ANTECEDENTES`, `RESPUESTAS_ADMISION`).
- **Campos Tipificantes (Prefijos obligatorios):**
  - **Llave primaria (PK):** `__Pk_<Entidad>` (doble guion bajo, PascalCase, ej. `__Pk_Sesion`, `__Pk_Atencion`, `__Pk_Paciente`). *Opciones: Auto-enter Calculation `Get ( UUID )`, Required Value, Unique.*
  - **Llave foránea (FK):** `_Fk_<Entidad>` (un guion bajo, PascalCase, ej. `_Fk_Paciente`, `_Fk_Atencion`, `_Fk_Admision`).
  - **Constantes / Banderas:** `x_<Nombre>` (ej. `x_Activo`, `x_True`, `x_False`).
  - **Campos de auditoría:** `z_CreationTimestamp`, `z_CreatedBy`, `z_ModificationTimestamp`, `z_ModifiedBy` (*Can't Modify Auto*).
  - **Cálculos / Globales:** `c_<Nombre>` (ej. `c_IMC`, `c_Edad`), `g_<Nombre>` (ej. `g_Busqueda_Paciente`).
  - **Campos de datos:** PascalCase con guion bajo si aplica, sin tildes (ej. `Fecha_Atencion`, `Motivo_Consulta`, `Peso_Kg`, `Talla_Cm`).
- **Arquitectura Anchor-Buoy (Ancla y Boyas):**
  - **Ancla principal de interfaz:** `sesion` (tabla `SESION`).
  - **Boyas desde `sesion`:** `sesion_<TABLA>__<proposito>` (ej. `sesion_PACIENTES__all`, `sesion_PACIENTES__selected`, `sesion_COMPROMISOS__selected`, `sesion_ADULTOS__list`, `sesion_ADMISIONES__selected`, `sesion_ATENCIONES__selected`, `sesion_ALERGIAS__list`, `sesion_ANTECEDENTES__list`).
  - **Colores del Gráfico de Relaciones:** Tablas Originales → Celeste; Tabla Ocurrencia → Gris; Crear Registros (`__new`) → Verde; Filtrar Listas → Fucsia. Patrón `__all`: `SESION::x_True = sesion_TABLA__all::x_True`.
  - **Carpetas de Layouts (Presentaciones):** `Interfaz` (basadas en `SESION`), `Tarjetas` (*Card Windows* basadas en `SESION`), separador, y tablas base en MAYÚSCULAS (`PACIENTES`, `ATENCIONES`, etc.).
  - **Carpetas de Scripts (Guiones):** `Open`, `Settings`, `<Modulo>` (ej. `Admision`, `Triaje`), `Navigation`, `Close`, usando separadores y nombres claros por acción (`Open Card ...`, `Select ...`, `Register ...`, `Cancel ...`) o prefijo `GUI_<Modulo>_<Accion>`.

## 4. Reglas de Comunicación y Explicación
- Explicar siempre el **para qué** y el **porqué** de cada configuración, campo, relación o guion que se proponga.
- Cada término técnico o palabra en inglés de FileMaker (ej. *Layout*, *Script*, *Trigger*, *Portal*, *Commit*, *UUID*, *Anchor-Buoy*) debe ir acompañado de su **traducción y explicación breve en español**.
