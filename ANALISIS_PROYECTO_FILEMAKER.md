# DIAGNÓSTICO TÉCNICO, MODELO DE DATOS Y PROPUESTA DE IMPLEMENTACIÓN EN CLARIS FILEMAKER
## Sistema de Gestión Médica, Enfermería y Admisión Social — "Centro Médico Padre Vicente"

---

### Control del Documento
- **Documento:** Diagnóstico Técnico, MER, DER y Arquitectura FileMaker
- **Archivo Destino:** `ANALISIS_PROYECTO_FILEMAKER.md`
- **Versión:** 1.0.0
- **Fecha de Análisis:** 17 de noviembre de 2026
- **Rol:** Ingeniero de Sistemas, Analista Funcional, Arquitecto de Datos y Desarrollador Sénior Claris FileMaker
- **Estado:** Análisis y Diseño de Arquitectura (Documentos fuente intactos)

---

## 1. RESUMEN EJECUTIVO

El presente informe constituye el análisis técnico-funcional integral y la propuesta de arquitectura de software para el sistema de información clínica, admisión social y control de enfermería del Centro Médico (referenciado en la documentación como "Consulta Padre Vicente" / "App DIA").

El centro presta servicios de salud ambulatoria gratuita y asistencial, combinando evaluación socioeconómica de vulnerabilidad (triaje social), consentimiento y compromiso anual legal/institucional, triaje de enfermería (signos vitales y somatometría), consulta médica general, administración y dotación de medicamentos básicos con control de lotes y vencimientos, y un circuito de derivación a trabajo social, terapia especializada, asistencia legal o centros de mayor complejidad (MRF / centros externos).

### Diagnóstico de Madurez y Hallazgos Críticos
1. **Desfase entre el MER preliminar y la realidad clínica:** El modelo conceptual existente en DrawIO (`MER_App_DIA_CentroMedico_v2.drawio`) plantea 11 entidades básicas, pero colapsa datos críticos en campos planos (p. ej. contactos de menores, tutores y traslados autorizados dentro de `PACIENTES`), omite signos vitales fundamentales formalizados en la Ficha Médica (`talla`, `frecuencia respiratoria`, `frecuencia cardíaca`, `saturación O2`, `glicemia`), no contempla una entidad para el documento anual de Compromiso/Consentimiento ni para las Derivaciones de Trabajo Social, y fusiona la prescripción médica con el movimiento de inventario, impidiendo registrar recetas que no entregan medicamentos físicos.
2. **Contradicciones en el circuito operativo:** Existe discrepancia entre el flujo cronológico observado en la carta técnica (admisión social y consentimiento previo a la atención clínica; ~18 min administrativos + ~17 min clínicos = ~35-40 min totales) y el diagrama de flujo oficial (donde la evaluación de la ficha de admisión aparece posterior a la consulta médica para autorizar o denegar medicamentos). Además, la Ficha de Admisión Especial asigna al médico el llenado administrativo durante una emergencia, lo cual vulnera la buena práctica clínica.
3. **Inconsistencias en el instrumento de evaluación socioeconómica:** La carta técnica del 27 de agosto de 2026 clasifica como no relevantes tres preguntas del instrumento (transporte, gasto en medicamentos, lugar de atención previa), recomendando añadir número de hijos y ocupación. No obstante, el formulario de 12 preguntas sigue sumando un puntaje máximo de 26 puntos con rangos de corte fijos (15–26, 7–14, 0–7). Cualquier cambio en el cuestionario impacta la escala de estratificación social.
4. **Viabilidad en Claris FileMaker:** La plataforma Claris FileMaker (versiones 19, 2023 / 2024 / 21) es ideal para este ecosistema asistencial gracias a su motor relacional ágil, la capacidad de firma digital táctil nativa en iPad (`Insert from Device` / `Insertar desde dispositivo`), la ejecución de transacciones controladas (`Open Transaction`, `Commit Transaction`, `Revert Transaction`) y la segregación estricta de privilegios por roles (Recepción/Enfermería, Médico, Asistencia Social, Farmacia y Administración).

---

## 2. INVENTARIO EXHAUSTIVO Y REVISIÓN DOCUMENTAL

Se realizó un recorrido completo de la carpeta del proyecto `c:\Users\Jesus\Desktop\Sistema-Enfer\`. A continuación se detalla el registro de cada documento inspeccionado, su integridad de lectura, su aporte técnico y las evidencias extraídas:

### 2.1. Registro de Archivos Inspeccionados

| Nombre del Archivo | Formato / Tamaño | Estado de Lectura | Aporte Principal al Proyecto |
| :--- | :--- | :--- | :--- |
| `Informe_de_enfermeria_con_flujo_oficial.pdf` | PDF (630 KB, 7 páginas) | Leído al 100% (inspección visual y OCR página por página) | Documento matriz oficial emitido por "LA CONSULTORA Tecnología y Servicios". Contiene carta técnica de tiempos, flujos, fichas de admisión regular y especial, ficha de compromiso anual y ficha médica clínica con logotipo de "Consulta Padre Vicente". |
| `Informe_Enfermeria_Actualizado.html` | HTML / CSS / JS / Mermaid (39.6 KB, 792 líneas) | Leído al 100% | Versión digital interactiva para impresión y pantalla del informe de enfermería. Incluye el código fuente formalizado del diagrama Mermaid (`Flujo_Enfermeria_26-09-11`) y el diseño responsive de los formularios impresos. |
| `MER_App_DIA_CentroMedico_v2.drawio` | XML DrawIO (52.3 KB, 175 elementos) | Leído al 100% (análisis estructural mediante script de parsing XML) | Modelo Entidad–Relación preliminar de la base de datos "App DIA (Centro Médico)". Define 11 entidades, 49 atributos y 13 relaciones con cardinalidades explícitas (min, max). |
| `MER_App_DIA_CentroMedico_v2 (1).drawio` | XML DrawIO (52.3 KB) | Leído al 100% | Copia redundante idéntica (verificado por SHA-256: `EFF977B59A3E2B5689E6BEACD2B416A63B45987A4811C916C7EBD32DFAB3170E`). |
| `MER enfermeria.pdf` | PDF (130 KB, 1 página vectorial) | Leído al 100% | Renderizado gráfico exportado directamente del diagrama DrawIO `MER_App_DIA_CentroMedico_v2.drawio`. Confirma visualmente la disposición de nodos y relaciones. |
| `pagina_2_flujo_oficial.png` | Imagen PNG (374 KB, 1200x1600 px) | Leído al 100% | Captura del borrador de trabajo del diagrama de flujo. Revela una doble capa con anotaciones amarillas manuscritas/gráficas que asignan nombres reales a los roles: "Helen" (Enfermera) y "Javier" (Médico Dr. Javier). |

*Nota sobre cobertura:* Ningún archivo quedó sin revisar. No existen subcarpetas adicionales ni fuentes binarias opacas en el directorio del proyecto.

---

### 2.2. Hallazgos Sustentados por Fuente, Página y Sección

1. **Tiempos de Atención y Capacidad Operativa:**
   - *Fuente:* `Informe_de_enfermeria_con_flujo_oficial.pdf`, Pág. 1 / `Informe_Enfermeria_Actualizado.html`, líneas 274-279.
   - *Evidencia:* Actividad de prueba realizada en Santa Cruz, 27 de agosto de 2026. Llenado de admisión social, compromiso e historial clínico inicial: **18 minutos** (sin signos vitales ni antecedentes). Atención clínica: **17 minutos** (signos vitales, medidas, valoración médica, prescripción). Proceso total: **~40 minutos** por paciente nuevo.
2. **Incidencias Reales de Identificación del Paciente:**
   - *Fuente:* `Informe_de_enfermeria_con_flujo_oficial.pdf`, Pág. 1, sección "Observaciones durante la atención".
   - *Evidencia:* Se registró el caso de una madre que acudió con su hijo sin recordar su número de carnet de identidad (CI) ni su teléfono por extravío. Se subraya la necesidad de mecanismos de búsqueda fonética, aproximada y validación en dos pasos para evitar duplicación de historiales clínicos.
3. **Puntuación y Categorización Socioeconómica (Triaje Social):**
   - *Fuente:* `Informe_de_enfermeria_con_flujo_oficial.pdf`, Págs. 3 y 4 / `Informe_Enfermeria_Actualizado.html`, líneas 407-576.
   - *Evidencia:* Cuestionario de 12 preguntas con puntajes ponderados (máximo 26 puntos). Estratos:
     - **15 a 26 puntos:** Consulta médica gratuita + medicamento completo según disponibilidad de stock.
     - **7 a 14 puntos:** Consulta médica gratuita; medicamento condicionado a criterio exclusivo del médico.
     - **0 a 7 puntos:** Consulta médica de orientación únicamente + derivación externa obligatoria (sin despacho de medicamentos).
4. **Casos Especiales de Admisión y Excepción Inmediata:**
   - *Fuente:* `Informe_de_enfermeria_con_flujo_oficial.pdf`, Pág. 6 / `Informe_Enfermeria_Actualizado.html`, líneas 720-754.
   - *Evidencia:* Ingreso directo gratuito sin cómputo de puntaje para: Embarazada sin control prenatal, Menor de 5 años, Adulto mayor que vive solo, Casos de emergencia médica, Descompensación, Brote alérgico severo, Intoxicación, Espasmos agudos, o detección de violencia intrafamiliar/vulnerabilidad personal (Bloque A, Pregunta 1: realizada a solas sin acompañantes). Además existe un casillero de "Excepción por Criterio Profesional" con justificación obligatoria.
5. **Compromiso Legal y Protección de Menores:**
   - *Fuente:* `Informe_de_enfermeria_con_flujo_oficial.pdf`, Pág. 5 / `Informe_Enfermeria_Actualizado.html`, líneas 580-692.
   - *Evidencia:* Autorización de Atención en Salud con validez anual ("Gestión 20__"). Excluye expresamente emisión de bajas médicas escolares/laborales, certificados forenses y tratamientos crónicos complejos. Para menores de 18 años exige: identificación del tutor legal, teléfono de emergencia secundario con persona de contacto, y hasta dos adultos delegados expresamente para acompañar al menor (Nombre, CI y Parentesco).
6. **Set Formal de Parámetros Clínicos (Ficha Médica):**
   - *Fuente:* `Informe_de_enfermeria_con_flujo_oficial.pdf`, Pág. 7 ("CENTRO MÉDICO - MEDICINA Y ENFERMERÍA GENERAL - CONSULTA Padre Vicente").
   - *Evidencia:* Datos clínicos estandarizados:
     - *Signos Vitales y Somatometría:* Peso (kg), Talla (cm), Presión Arterial (mmHg), Frecuencia Cardíaca (lpm), Temperatura (°C), Frecuencia Respiratoria (rpm), IMC ($kg/m^2$), Saturación de Oxígeno ($SpO_2\%$), Glicemia ($mg/dL$).
     - *Alergias Tipificadas:* Penicilinas, Paracetamol, Metamizol, Ibuprofeno, Otros.
     - *Antecedentes Patológicos:* Hipertensión, Asma, Diabetes, Insuficiencia Renal, Epilepsia, Anemia, Otros.
     - *Campos Narrativos:* Procedimiento de consulta y Medicación prescrita/recetada.

---

### 2.3. Clasificación Epistemológica: Documentado, Deducido y Propuesto

Para garantizar la honestidad intelectual y la máxima precisión técnica, se discrimina rigurosamente el origen de cada definición:

```
[DOCUMENTADO]  -> Extraído textualmente o gráficamente de los archivos fuente analizados.
[DEDUCIDO]     -> Consecuencia lógica directa o regla operativa derivada del cruce de fuentes.
[PROPUESTO]    -> Aporte de ingeniería de software y arquitectura Claris FileMaker para robustecer el sistema.
```

- **Documentado:**
  - Los 12 ítems del cuestionario socioeconómico y su puntaje de 0 a 26 (`Informe_de_enfermeria_con_flujo_oficial.pdf`, Pág. 3).
  - Los 3 rangos de resultado de admisión (`Informe_de_enfermeria_con_flujo_oficial.pdf`, Pág. 4).
  - La vigencia anual de la ficha de compromiso (`Informe_de_enfermeria_con_flujo_oficial.pdf`, Pág. 5).
  - Los signos vitales de la Ficha Médica (`Informe_de_enfermeria_con_flujo_oficial.pdf`, Pág. 7).
  - Los roles "Helen" (Enfermera) y "Javier" (Médico) (`pagina_2_flujo_oficial.png`).
  - La estructura de 11 entidades de la base de datos `MER_App_DIA_CentroMedico_v2.drawio`.
- **Deducido:**
  - El sistema atiende a una población de alta vulnerabilidad socioeconómica en Santa Cruz (Bolivia), sujeta a pérdida de documentos de identidad y trabajo informal/eventual.
  - La "Gestión Anual" en la ficha de compromiso implica que un paciente no necesita volver a firmar el consentimiento en cada visita, pero sí al inicio de cada año calendario o cuando se cumplan 365 días.
  - La "Ficha de Admisión Especial" se utiliza como vía rápida para saltarse el cuestionario socioeconómico de 12 preguntas cuando concurren criterios de triaje clínico o vulnerabilidad manifiesta.
  - La separación entre "Receta Médica" y "Movimiento de Inventario": Si un paciente tiene puntaje de 0 a 7 (o 7 a 14 sin autorización médica), el médico emite la indicación escrita para farmacia externa, pero la farmacia interna no despacha ningún producto.
- **Propuesto:**
  - Desacoplar la firma de compromiso de la tabla `ADMISIONES` y crear una entidad `COMPROMISOS_ANUALES` con versionado y contenedor para firma digital en iPad.
  - Crear la entidad `ADULTOS_AUTORIZADOS` relacionada con `PACIENTES` para normalizar los acompañantes de menores de edad, en lugar de campos de texto planos.
  - Crear una entidad `RESPUESTAS_ADMISION` para parametrizar las preguntas del cuestionario socioeconómico. Esto permite modificar las preguntas sugeridas en la carta técnica (quitar transporte, agregar ocupación e hijos) sin alterar la estructura física de la base de datos ni romper las tablas.
  - Crear las entidades `RECETAS` y `DETALLE_RECETA`, intermedias entre `ATENCIONES` y `MOVIMIENTOS`, para salvaguardar la prescripción médica con independencia del stock físico o de la aprobación social.
  - Incorporar la entidad `DERIVACIONES` para canalizar los casos que pasan a Asistencia Social (Legal, Terapia Psicológica, MRF o Centros Externos).

---

### 2.4. Contradicciones Detectadas entre Fuentes y Resolución Arquitectónica

#### Contradicción 1: Secuencia Operativa del Triaje Social (¿Antes o Después de la Consulta Médica?)
- *Fuente A:* `Informe_de_enfermeria_con_flujo_oficial.pdf`, Pág. 1 (Carta Técnica). El llenado de la admisión y compromiso toma 18 min al inicio, previo a los 17 min de consulta médica. En `pagina_2_flujo_oficial.png` (capa amarilla superior), "Helen: Hace el check list" se ubica en el nodo de recepción.
- *Fuente B:* `Informe_Enfermeria_Actualizado.html`, Pág. 2 (Flujo Mermaid oficial) y `Informe_de_enfermeria_con_flujo_oficial.pdf`, Pág. 2. En el camino no urgente, el flujo indica: *Dr. elabora historial clínico -> Enf. hace firmar consentimiento -> Enf. toma signos vitales -> Dr. realiza consulta y diagnóstico -> ¿Requiere derivación? -> Si NO: ¿Aprobado por ficha de admisión?*
- *Impacto y Decisión de Diseño:* Es ineficiente y desgastante para el personal que un médico atienda a un paciente sin saber de antemano si el paciente califica para dotación de medicamentos gratuitos o si requiere derivación inmediata. Además, viola el flujo de trabajo estándar en centros de salud ambulatorios.
  - **Resolución Arquitectónica:** Se implementa un **Flujo Flexible en FileMaker**: La admisión social se registra en recepción/enfermería al llegar el paciente (generando el estado de aprobación social previo). Sin embargo, el médico en su pantalla de consulta visualiza el indicador de aprobación social en tiempo real y, en caso de que el paciente haya ingresado de urgencia directa, el médico o la enfermera pueden completar la admisión especial sin bloquear la atención médica inmediata.

#### Contradicción 2: Contenido de la Ficha de Admisión vs. Ponderación de 26 Puntos
- *Fuente A:* Carta Técnica (Pág. 1): Considera "No relevante" las preguntas 10 (Transporte), 11 (Dejar de comprar medicamentos últimos 3 meses) y el lugar de atención previa. Pide agregar número de hijos y ocupación.
- *Fuente B:* Formulario impreso de Ficha de Admisión (Pág. 3): Mantiene las 12 preguntas originales, incluyendo la 10 y la 11, totalizando exactamente 26 puntos.
- *Impacto y Decisión de Diseño:* Si se suprimen físicamente las preguntas 10 y 11 del formulario en la base de datos, el puntaje total baja de 26 a 22 puntos. Si los umbrales de decisión (15 a 26 / 7 a 14 / 0 a 7) no se recalculan matemáticamente, el 80% de los pacientes quedaría clasificado en categorías inferiores sin acceso a medicamentos.
  - **Resolución Arquitectónica:** En el Diccionario de Datos y en FileMaker se diseña una tabla de configuración de preguntas y baremos (`PREGUNTAS_BAREMO` y `RESPUESTAS_ADMISION`). El motor calculará el puntaje porcentualizado o permitirá parametrizar dinámicamente el puntaje de cada pregunta y los umbrales de aprobación sin necesidad de modificar el esquema relacional.

#### Contradicción 3: Responsable de la "Ficha de Admisión Especial" en Emergencias
- *Fuente A:* Flujo oficial (Pág. 2 del PDF y Mermaid): Indica "Dr.: Ficha de admisión especial".
- *Fuente B:* Ficha de Admisión Especial (Pág. 6 del PDF): En el pie de página dice claramente: *"Nombre y firma de quien aplicó la ficha"*, y en el encabezado indica: *"Servicio de consulta médica gratuita · Uso interno del personal de enfermería"*.
- *Impacto y Decisión de Diseño:* En una emergencia real (descompensación, brote alérgico, intoxicación aguda), obligar al médico a rellenar un formulario administrativo antes de estabilizar al paciente atenta contra la vida del paciente.
  - **Resolución Arquitectónica:** En FileMaker, el botón de "Atención Inmediata por Emergencia" abre directamente el módulo médico-clínico con un solo clic. El registro de la admisión especial queda en estado "Pendiente de Regularización Administrativa", pudiendo ser formalizado posteriormente por el personal de enfermería o trabajo social una vez estabilizado el paciente.

---

## 3. INTERPRETACIÓN DEL FUNCIONAMIENTO DEL PROYECTO

### 3.1. Objetivo y Alcance del Sistema
- **Objetivo General:** Sistematizar, agilizar y controlar de manera unificada el ciclo integral de atención en el Centro Médico "Consulta Padre Vicente", abarcando el triaje socioeconómico, el control de compromisos legales anuales, el expediente clínico y signos vitales, la prescripción médica, la dispensación farmacéutica de inventario por lotes y las derivaciones multidisciplinarias.
- **Alcance Operativo:**
  - Reducción del tiempo administrativo de admisión de 18 a menos de 5 minutos mediante interfaces táctiles y búsquedas rápidas.
  - Cero duplicidad en la captura de datos personales y antecedentes.
  - Registro histórico inalterable de signos vitales y evoluciones médicas.
  - Trazabilidad estricta de medicamentos: desde la recepción de lote y fecha de vencimiento hasta la entrega física al paciente vinculada a la consulta.
  - Seguimiento y cierre de derivaciones a Asistencia Social, Terapia, MRF y centros de referencia externa.

---

### 3.2. Catálogo de Usuarios y Roles de Seguridad

| Rol de Usuario | Actor Documentado | Responsabilidades y Privilegios en el Sistema |
| :--- | :--- | :--- |
| **Enfermería / Admisión** | Helen / Personal de Enfermería | Búsqueda y alta de pacientes; captura de ficha de admisión socioeconómica (cálculo de puntaje automático); gestión de firma digital de compromiso anual; toma y captura de signos vitales y medidas somatométricas; administración directa de medicamentos indicados; despacho en farmacia interna. |
| **Médico General** | Dr. Javier / Personal Médico | Acceso completo al historial clínico del paciente; registro de motivo de consulta, examen físico, diagnóstico (CIE-10 o tipificado); prescripción médica de medicamentos; autorización de excepciones de medicación por criterio profesional; orden de derivación a Trabajo Social o especialidades; registro de reconsultas. |
| **Trabajo Social / Derivaciones** | Asistente Social | Recepción y gestión de casos derivados; atención de casos vulnerables (violencia intrafamiliar, sospecha de abuso); clasificación del tipo de derivación (Legal, Terapia Psicológica, Asistencia Social MRF, Sugerencia de Centro Externo); seguimiento del caso. |
| **Encargado de Farmacia / Almacén** | Enfermería / Administrador | Registro de ingresos de medicamentos, alta de lotes con fechas de caducidad; ajustes de inventario; consulta de existencias y alertas automáticas de vencimiento próximo o quiebre de stock mínimo. |
| **Administrador del Sistema** | Ingeniero / Coordinador | Gestión de usuarios, cuentas y privilegios; configuración de baremos y preguntas socioeconómicas; auditoría de transacciones; emisión de reportes estadísticos y epidemiológicos consolidados. |

---

### 3.3. Reconstrucción de Procesos de Negocio

#### Proceso 1: Recepción, Identificación y Triaje Socioeconómico
- **Iniciador:** Paciente / Tutor en ventanilla de recepción.
- **Actor Responsable:** Personal de Enfermería (Helen).
- **Datos Recibidos:** Nombres y apellidos, C.I., fecha de nacimiento, edad, barrio/zona, teléfono, medio por el cual conoció el servicio.
- **Decisiones Operativas:**
  - ¿El paciente ya cuenta con historial clínico registrado?
    - *Sí:* Cargar datos existentes y verificar si el Compromiso Anual de la gestión vigente está firmado.
    - *No:* Crear registro de paciente nuevo, verificando coincidencias fonéticas para evitar duplicados.
  - ¿Es una urgencia/emergencia médica manifiesta o criterio de ingreso directo?
    - *Sí:* Activar ruta rápida "Admisión Especial", omitir el cuestionario socioeconómico de 12 preguntas y pasar de inmediato a atención médica.
    - *No:* Aplicar cuestionario socioeconómico de 12 preguntas (Puntaje 0 a 26).
- **Excepciones:** Paciente indocumentado o que no recuerda C.I./teléfono: el sistema genera un código identificador temporal (`ID_TEMPORAL`) y permite continuar la atención sin bloquear el registro clínico.
- **Resultado:** Paciente admitido con estrato social definido (Aprobado completo / Aprobado condicionado / No aprobado con derivación externa).

#### Proceso 2: Formalización del Compromiso y Consentimiento Anual
- **Iniciador:** Enfermería tras la admisión.
- **Actor Responsable:** Paciente o Tutor Legal ante Enfermería.
- **Datos Recibidos:** C.I. del responsable, dirección, teléfonos de emergencia, relación de parentesco, datos de hasta dos adultos autorizados para traslado de menores.
- **Decisiones:** ¿Paciente menor de 18 años? Si es afirmativo, es obligatorio el registro completo del tutor y al menos un adulto autorizado.
- **Resultado:** Documento de compromiso anual firmado digitalmente en pantalla táctil (iPad/FileMaker Go), almacenado en el repositorio inmutable del expediente.

#### Proceso 3: Triaje Clínico de Enfermería
- **Iniciador:** Llamado a sala de triaje.
- **Actor Responsable:** Personal de Enfermería.
- **Datos Recibidos:** Peso, Talla, Presión Arterial, F.C., Temperatura, F.R., Saturación $SpO_2$, Glicemia, Alergias conocidas y Medicamentos actuales.
- **Cálculos Automáticos del Sistema:** Cálculo instantáneo de IMC ($IMC = \frac{peso}{talla^2}$) con clasificación semafórica (Bajo peso, Normal, Sobrepeso, Obesidad I-III).
- **Resultado:** Registro de signos vitales vinculado a la atención diaria del paciente, listo en la bandeja del médico.

#### Proceso 4: Consulta Médica, Diagnóstico y Prescripción
- **Iniciador:** Médico al llamar al paciente desde su terminal.
- **Actor Responsable:** Médico General (Dr. Javier).
- **Datos Recibidos:** Signos vitales capturados, historial previo de antecedentes, motivo de consulta reportado por el paciente.
- **Decisiones Clínicas:**
  - ¿El cuadro clínico requiere derivación externa o especializada?
    - *Sí:* Registrar orden de derivación y enviar expediente a bandeja de Trabajo Social.
    - *No:* Formular diagnóstico clínico y prescribir tratamiento farmacológico.
  - En prescripción farmacológica:
    - Si el paciente tiene aprobación social completa (15–26 pts) o Admisión Especial: la receta genera solicitud de despacho gratuito a farmacia interna.
    - Si el paciente tiene aprobación condicionada (7–14 pts): el médico debe marcar la casilla explícita de "Autorización por Criterio Profesional" para liberar el despacho de medicamentos del centro.
    - Si el paciente tiene 0–7 pts: el sistema genera exclusivamente la receta médica impresa para adquisición en farmacias externas, sin afectar el inventario del centro médico.
- **Resultado:** Consulta médica cerrada, diagnóstico registrado y receta médica emitida.

#### Proceso 5: Dispensación y Descargo de Medicamentos
- **Iniciador:** Paciente en área de botiquín/farmacia con indicación médica.
- **Actor Responsable:** Enfermería / Farmacia.
- **Datos Recibidos:** ID de Atención / Receta médica autorizada.
- **Decisiones:** Validación de disponibilidad de stock por método FEFO (First Expired, First Out - Primero en Vencer, Primero en Salir).
- **Resultado:** Egreso físico del medicamento, generación del registro inmutable en `MOVIMIENTOS`, descuento de stock en `LOTES` y entrega documentada al paciente.

#### Proceso 6: Reconsulta y Seguimiento
- **Iniciador:** Agendamiento médico o retorno espontáneo del paciente.
- **Actor Responsable:** Médico / Enfermería.
- **Flujo:** El paciente no requiere volver a llenar la admisión socioeconómica si la tiene vigente en el año; pasa directamente a toma de signos vitales por enfermería y valoración médica de control.

---

### 3.4. Comparativa Operativa: Flujo Actual vs. Flujo Propuesto

```
+-------------------------------------------------------------------------------+
|                       OPERACIÓN ACTUAL (Papel y Retrasos)                    |
+-------------------------------------------------------------------------------+
| Paciente llega -> Formulario papel 18 min -> Espera en pasillo ->            |
| Signos vitales en papel -> Ficha médica manual en papel 17 min ->              |
| Médico receta a mano -> Enfermería revisa a mano si califica ->               |
| Despacho en cuaderno de inventario -> Riesgo de extravío de historial (40 min)|
+-------------------------------------------------------------------------------+
                                      |
                                      v
+-------------------------------------------------------------------------------+
|                 FLUJO PROPUESTO CLARIS FILEMAKER (Optimizado)                |
+-------------------------------------------------------------------------------+
| 1. Búsqueda instantánea C.I./Nombre en iPad/PC (< 30 seg).                   |
| 2. Si existe y compromiso vigente: Pasa directo a Triaje.                     |
| 3. Si es nuevo: Captura ágil de Admisión y firma táctil en iPad (< 4 min).   |
| 4. Enfermería captura Signos Vitales en FileMaker (IMC automático) (< 3 min).|
| 5. Médico visualiza signos, antecedentes y estado social en tiempo real.     |
| 6. Prescripción con sugerencia FEFO de lotes disponibles.                    |
| 7. Despacho validado con 1 clic y descuento automático de stock.             |
| TIEMPO TOTAL ESTIMADO POR PACIENTE NUEVO: 12 a 15 MINUTOS (Ahorro > 60%).     |
+-------------------------------------------------------------------------------+
```

---

## 4. MODELO ENTIDAD–RELACIÓN (MER)

### 4.1. Modelo Conceptual y Justificación de Entidades

El modelo conceptual extiende y formaliza la arquitectura preliminar de 11 tablas de DrawIO para dar cobertura al 100% de los requerimientos clínicos, legales y administrativos documentados:

1. **`PACIENTES`:** Entidad maestra central. Representa a la persona que recibe la atención. Hechos: Identidad civil, demografía, contacto de emergencia y estado vital.
2. **`COMPROMISOS_ANUALES`:** Documento legal anual de autorización de atención en salud y consentimiento informado. Un paciente tiene cero o muchos compromisos a lo largo de los años; cada compromiso pertenece a un único paciente y tiene vigencia de un año calendario (Gestión).
3. **`ADULTOS_AUTORIZADOS`:** Personas mayores de edad delegadas por el tutor legal para acompañar o retirar al menor. Relación $(1,N)$ con `PACIENTES` (un menor puede tener varios adultos autorizados; cada registro pertenece a un paciente).
4. **`ADMISIONES`:** Evento de triaje social o ingreso especial. Representa la evaluación socioeconómica en una fecha específica. Relación $(1,N)$ con `PACIENTES`.
5. **`RESPUESTAS_ADMISION`:** Entidad intermedia que almacena cada respuesta puntual del cuestionario de 12 preguntas por cada admisión. Permite auditoría analítica y flexibilidad ante cambios de preguntas sin alterar el esquema relacional.
6. **`ATENCIONES`:** Encuentro clínico ambulatorio. Hechos: Fecha/hora, signos vitales completos, somatometría, motivo de consulta, procedimiento médico realizado, diagnóstico y conducta. Relacionada obligatoriamente con una `ADMISION` habilitante y con el `PACIENTE`.
7. **`ANTECEDENTES_PATOLOGICOS`:** Catálogo de antecedentes clínicos (Diabetes, HTA, Asma, etc.).
8. **`PACIENTES_ANTECEDENTES`:** Tabla intermedia $(M:N)$ entre `PACIENTES` y `ANTECEDENTES_PATOLOGICOS`. Justificación: Un paciente puede padecer múltiples patologías y una patología afecta a muchos pacientes. Permite registrar fecha de diagnóstico, estado (activo/inactivo) y observaciones específicas.
9. **`ALERGIAS_CATALOGO`:** Catálogo de principios activos y sustancias alergénicas (Penicilinas, Paracetamol, Ibuprofeno, Metamizol, etc.).
10. **`PACIENTES_ALERGIAS`:** Tabla intermedia $(M:N)$ entre `PACIENTES` y `ALERGIAS_CATALOGO`. Almacena la severidad (Leve, Moderada, Severa/Anafilaxia) y el tipo de reacción observada.
11. **`RECETAS` y `DETALLE_RECETA`:** Desacoplamiento esencial de la atención médica y el movimiento físico. Una atención genera una receta con sus líneas de prescripción (medicamento, dosis, frecuencia, duración e indicación).
12. **`MEDICAMENTOS`:** Maestro de fármacos e insumos con denominación genérica, forma farmacéutica, concentración y umbrales de stock de seguridad.
13. **`CATEGORIAS_MED`:** Clasificación terapéutica (Analgésicos, Antibióticos, Antisépticos, Soluciones, etc.).
14. **`LOTES`:** Existencias físicas diferenciadas por número de lote y fecha de vencimiento. Relación $(1,N)$ con `MEDICAMENTOS`.
15. **`MOVIMIENTOS_INVENTARIO`:** Registro transaccional inmutable de kardex (Entradas por donación/compra, Salidas por dispensación en consulta, Bajas por vencimiento/deterioro). Vincula la receta y la atención con el lote específico.
16. **`CITAS`:** Programación de reconsultas o controles médicos y de enfermería.
17. **`DERIVACIONES`:** Gestión del flujo de salida hacia Asistencia Social, Terapia Psicológica, Área Legal, MRF o Centros Externos Hospitalarios.
18. **`USUARIOS`:** Personal del centro con credenciales de acceso, rol asignado y firma/sello profesional.

---

### 4.2. Justificación de Cardinalidades y Obligatoriedad Bidireccional

- **`PACIENTES` a `COMPROMISOS_ANUALES` $(0,N) \longleftrightarrow (1,1)$:**
  - *Sentido Paciente -> Compromiso:* Un paciente recién registrado puede existir brevemente antes de firmar el compromiso $(0,N)$, pero con el tiempo tendrá uno por cada gestión anual atendida.
  - *Sentido Compromiso -> Paciente:* Un compromiso no puede existir en el vacío; requiere obligatoriamente pertenecer a un único paciente $(1,1)$.
- **`PACIENTES` a `ADMISIONES` $(0,N) \longleftrightarrow (1,1)$:**
  - *Sentido Paciente -> Admisión:* Un paciente puede registrarse y tener cero o múltiples admisiones a lo largo de su historial $(0,N)$.
  - *Sentido Admisión -> Paciente:* Toda admisión requiere de forma estricta e indispensable un paciente identificado $(1,1)$.
- **`ADMISIONES` a `ATENCIONES` $(0,N) \longleftrightarrow (1,1)$:**
  - *Sentido Admisión -> Atención:* Una admisión social habilita una o varias atenciones en el período o puede quedar en cero si el paciente fue derivado externamente sin atención médica inmediata $(0,N)$. (En el DrawIO figuraba `(0,1)`, pero en la operación real una admisión anual/semestral habilita reconsultas sucesivas).
  - *Sentido Atención -> Admisión:* Toda atención clínica ambulatoria debe estar amparada por un registro de admisión (regular o especial) $(1,1)$.
- **`ATENCIONES` a `RECETAS` $(0,1) \longleftrightarrow (1,1)$:**
  - Una atención puede concluir sin prescripción médica farmacológica $(0,1)$, pero una receta médica pertenece indefectiblemente a una única atención $(1,1)$.
- **`RECETAS` a `DETALLE_RECETA` $(1,N) \longleftrightarrow (1,1)$:**
  - Una receta no existe sin al menos un fármaco prescrito $(1,N)$, y cada renglón pertenece a una única receta $(1,1)$.
- **`DETALLE_RECETA` a `MOVIMIENTOS_INVENTARIO` $(0,N) \longleftrightarrow (0,1)$:**
  - Si el paciente no califica para medicamentos gratuitos o no hay stock, la línea de receta no genera movimiento físico de inventario $(0,N)$. Si se despacha, genera el movimiento de salida contra el lote $(0,1)$.
- **`MEDICAMENTOS` a `LOTES` $(0,N) \longleftrightarrow (1,1)$:**
  - Un medicamento de catálogo puede no tener lotes activos en un momento dado $(0,N)$, pero un lote físico obligatoriamente referencia a su medicamento matriz $(1,1)$.

---

### 4.3. Diccionario de Datos del Modelo Lógico

El siguiente diccionario de datos normalizado especifica todos los campos del sistema, sus tipos de datos nativos en Claris FileMaker, restricciones de clave, obligatoriedad, reglas de validación y la justificación de negocio extraída de los documentos:

| Tabla | Campo | Significado / Descripción | Tipo FileMaker | Clave | Oblig. | Validación / Regla de Negocio | Fuente o Justificación |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PACIENTES** | `id_paciente` | Identificador único universal del paciente | Texto | PK | Sí | Autogenerado `Get(UUID)` único | MER DrawIO / Arquitectura FileMaker |
| PACIENTES | `nombres` | Nombres de pila del paciente | Texto | Ninguna | Sí | No vacío | Ficha Médica / Admisión Pág. 3 |
| PACIENTES | `primer_apellido` | Primer apellido (paterno) | Texto | Ninguna | Sí | No vacío | Ficha Médica / Admisión Pág. 3 |
| PACIENTES | `segundo_apellido` | Segundo apellido (materno) | Texto | Ninguna | No | Opcional | Ficha Médica / Admisión Pág. 3 |
| PACIENTES | `nombre_completo` | Nombre completo indexado para búsqueda rápida | Cálculo | Ninguna | Sí | `nombres & " " & primer_apellido & " " & segundo_apellido` | MER DrawIO / Usabilidad |
| PACIENTES | `ci_numero` | Cédula de identidad (número) | Texto | AK | No | Numérico o alfanumérico; permite temporal si extraviado | Ficha Admisión Pág. 3 / Obs. Carta Pág. 1 |
| PACIENTES | `ci_expedicion` | Departamento de expedición del carnet | Texto | Ninguna | No | Lista de valores: SC, LP, CB, OR, PT, TJ, CH, BE, PA | Deducido por contexto Bolivia |
| PACIENTES | `ci_estado` | Condición del documento | Texto | Ninguna | Sí | Lista: "Vigente", "Extraviado", "No posee", "En trámite" | Obs. Carta Técnica Pág. 1 |
| PACIENTES | `fecha_nacimiento` | Fecha de nacimiento exacta | Fecha | Ninguna | Sí | Fecha válida $\le Get(CurrentDate)$ | Ficha Admisión Pág. 3 |
| PACIENTES | `edad_anios` | Edad cronológica calculada automáticamente | Cálculo | Ninguna | Sí | `Year(Get(CurrentDate)) - Year(fecha_nacimiento) - ...` | Ficha Admisión Pág. 3 |
| PACIENTES | `sexo` | Sexo biológico del paciente | Texto | Ninguna | Sí | Lista: "Femenino", "Masculino" | Ficha Médica / Protocolo clínico |
| PACIENTES | `barrio_zona` | Barrio, zona o comunidad de residencia | Texto | Ninguna | Sí | No vacío | Ficha Admisión Pág. 3 |
| PACIENTES | `direccion_domicilio` | Dirección detallada del domicilio | Texto | Ninguna | No | Texto libre | Ficha Compromiso Pág. 5 |
| PACIENTES | `telefono_contacto` | Teléfono principal del paciente o familia | Texto | Ninguna | No | Solo dígitos telefónicos | Ficha Admisión Pág. 3 |
| PACIENTES | `ocupacion` | Ocupación o actividad laboral principal | Texto | Ninguna | No | Texto libre | **Recomendación explícita Carta Pág. 1** |
| PACIENTES | `es_menor_edad` | Indicador si tiene menos de 18 años | Cálculo | Ninguna | Sí | `edad_anios < 18` | Ficha Compromiso Pág. 5 |
| PACIENTES | `canal_captacion` | Medio por el que conoció el servicio | Texto | Ninguna | Sí | Lista: "Colegio", "Redes sociales", "Amigo/Familiar", "Otra institución" | Ficha Admisión Pág. 3 |
| PACIENTES | `canal_captacion_otro`| Especificación si seleccionó otra institución | Texto | Ninguna | No | Requerido si canal = "Otra institución" | Ficha Admisión Pág. 3 |
| PACIENTES | `creado_por` | Usuario de auditoría de creación | Texto | Ninguna | Sí | Autointroducir nombre de cuenta | Auditoría / Buenas prácticas |
| PACIENTES | `fecha_creacion` | Marca de tiempo de registro en el sistema | Timestamp | Ninguna | Sí | Autointroducir fecha y hora | Auditoría |
| **COMPROMISOS_ANUALES** | `id_compromiso` | Identificador único del compromiso legal | Texto | PK | Sí | Autogenerado `Get(UUID)` único | Ficha Compromiso Pág. 5 |
| COMPROMISOS_ANUALES | `id_paciente` | Referencia al paciente firmante | Texto | FK | Sí | Validación de clave foránea existente | Relación PACIENTES |
| COMPROMISOS_ANUALES | `gestion_anio` | Año fiscal/calendario de validez | Número | Ninguna | Sí | 4 dígitos numéricos (ej. 2026) | Ficha Compromiso Pág. 5 |
| COMPROMISOS_ANUALES | `fecha_firma` | Fecha exacta en la que se suscribe | Fecha | Ninguna | Sí | Fecha válida | Ficha Compromiso Pág. 5 |
| COMPROMISOS_ANUALES | `lugar_firma` | Ciudad o localidad de suscripción | Texto | Ninguna | Sí | Valor por defecto: "Santa Cruz" | Ficha Compromiso Pág. 5 |
| COMPROMISOS_ANUALES | `tutor_nombre` | Nombre completo del padre, madre o tutor | Texto | Ninguna | No | Obligatorio si paciente es menor de 18 | Ficha Compromiso Pág. 5 |
| COMPROMISOS_ANUALES | `tutor_ci` | Cédula de identidad del tutor legal | Texto | Ninguna | No | Obligatorio si paciente es menor de 18 | Ficha Compromiso Pág. 5 |
| COMPROMISOS_ANUALES | `tutor_parentesco` | Relación con el menor | Texto | Ninguna | No | Lista: Padre, Madre, Abuelo/a, Tío/a, Tutor Legal | Ficha Compromiso Pág. 5 |
| COMPROMISOS_ANUALES | `tutor_telefono` | Teléfono de contacto directo del tutor | Texto | Ninguna | No | Obligatorio si paciente es menor de 18 | Ficha Compromiso Pág. 5 |
| COMPROMISOS_ANUALES | `emergencia_contacto` | Nombre de contacto alternativo en urgencias | Texto | Ninguna | No | Texto libre | Ficha Compromiso Pág. 5 |
| COMPROMISOS_ANUALES | `emergencia_telefono` | Teléfono alternativo de urgencias | Texto | Ninguna | No | Texto libre | Ficha Compromiso Pág. 5 |
| COMPROMISOS_ANUALES | `firma_digital_paciente`| Imagen de la firma táctil capturada en iPad | Contenedor | Ninguna | Sí | Objeto binario (PNG/JPEG) | MER DrawIO (`firma_digital_ipad`) |
| COMPROMISOS_ANUALES | `recibido_por_usuario` | Cuenta del profesional que valida y sella | Texto | FK | Sí | Referencia a USUARIOS | Ficha Compromiso Pág. 5 |
| COMPROMISOS_ANUALES | `estado_vigencia` | Estado de validez del consentimiento | Cálculo | Ninguna | Sí | `If(gestion_anio = Year(Get(CurrentDate)); "Vigente"; "Vencido")` | Regla anual documentada |
| **ADULTOS_AUTORIZADOS** | `id_adulto_aut` | Identificador único del adulto delegado | Texto | PK | Sí | Autogenerado `Get(UUID)` único | Ficha Compromiso Pág. 5 |
| ADULTOS_AUTORIZADOS | `id_paciente` | Referencia al paciente menor de edad | Texto | FK | Sí | Clave foránea PACIENTES | Ficha Compromiso Pág. 5 |
| ADULTOS_AUTORIZADOS | `nombre_completo` | Nombre completo de la persona autorizada | Texto | Ninguna | Sí | No vacío | Ficha Compromiso Pág. 5 |
| ADULTOS_AUTORIZADOS | `ci_numero` | Cédula de identidad de la persona autorizada| Texto | Ninguna | Sí | No vacío | Ficha Compromiso Pág. 5 |
| ADULTOS_AUTORIZADOS | `parentesco` | Vínculo familiar o afinidad | Texto | Ninguna | Sí | Lista o texto | Ficha Compromiso Pág. 5 |
| ADULTOS_AUTORIZADOS | `telefono` | Teléfono de localización | Texto | Ninguna | No | Formato telefónico | Ficha Compromiso Pág. 5 |
| **ADMISIONES** | `id_admision` | Identificador único de la admisión | Texto | PK | Sí | Autogenerado `Get(UUID)` único | MER DrawIO |
| ADMISIONES | `id_paciente` | Referencia al paciente evaluado | Texto | FK | Sí | Clave foránea PACIENTES | Relación PACIENTES |
| ADMISIONES | `fecha_admision` | Fecha en la que se efectúa la admisión | Fecha | Ninguna | Sí | Fecha válida | MER DrawIO |
| ADMISIONES | `hora_admision` | Hora de registro en ventanilla | Hora | Ninguna | Sí | Hora válida | Tiempos de atención Pág. 1 |
| ADMISIONES | `id_usuario_evaluador`| Usuario que efectúa la entrevista | Texto | FK | Sí | Referencia a USUARIOS | MER DrawIO (`evalua`) |
| ADMISIONES | `tipo_admision` | Modalidad de la admisión | Texto | Ninguna | Sí | Lista: "Regular con Puntaje", "Admisión Especial Directa", "Excepción Profesional" | Fichas Admisión Págs. 3 y 6 |
| ADMISIONES | `puntaje_social_total`| Puntuación calculada del cuestionario | Número | Ninguna | Sí | Rango de 0 a 26 (o suma de ítems) | Ficha Admisión Pág. 3 |
| ADMISIONES | `resultado_categoria` | Dictamen derivado del puntaje | Cálculo | Ninguna | Sí | `Case(puntaje >= 15; "Gratuita + Medicamento"; puntaje >= 7; "Gratuita; Medicamento Condicionado"; "Derivación / Sin Medicamento")` | Ficha Admisión Pág. 4 |
| ADMISIONES | `es_urgencia` | Indicador si ingresó como emergencia clínica | Número | Ninguna | Sí | Booleano (1 / 0) | MER DrawIO / Flujo Pág. 2 |
| ADMISIONES | `criterio_ingreso_directo`| Criterio que justificó ingreso directo | Texto | Ninguna | No | Lista: Embarazada sin control, Menor de 5 años, Adulto mayor solo, Emergencia, Descompensación, Brote alérgico, Intoxicación, Espasmos, Vulnerabilidad Bloque A | Ficha Especial Pág. 6 |
| ADMISIONES | `bloque_a_vulnerabilidad`| Detección en entrevista privada Bloque A | Número | Ninguna | Sí | Booleano (1: Sí / 0: No). Privado a solas. | Ficha Especial Pág. 6 |
| ADMISIONES | `bloque_a_observacion`| Observación o detalle confidencial Bloque A| Texto | Ninguna | No | Confidencial | Ficha Especial Pág. 6 |
| ADMISIONES | `excepcion_motivo` | Fundamento técnico de la excepción | Texto | Ninguna | No | Obligatorio si tipo = "Excepción Profesional" | Ficha Especial Pág. 6 |
| ADMISIONES | `estado_admision` | Estado del trámite de admisión | Texto | Ninguna | Sí | Lista: "Aprobada", "Observada", "Derivada Externa", "Cerrada" | Flujo Pág. 2 |
| **RESPUESTAS_ADMISION** | `id_respuesta` | Identificador de la respuesta puntual | Texto | PK | Sí | Autogenerado `Get(UUID)` único | Normalización Preguntas |
| RESPUESTAS_ADMISION | `id_admision` | Referencia a la admisión evaluada | Texto | FK | Sí | Clave foránea ADMISIONES | Relación ADMISIONES |
| RESPUESTAS_ADMISION | `numero_pregunta` | Número del ítem evaluado (1 al 12) | Número | Ninguna | Sí | Entero del 1 al 12 | Ficha Admisión Pág. 3 |
| RESPUESTAS_ADMISION | `texto_opcion` | Opción seleccionada por el encuestado | Texto | Ninguna | Sí | No vacío | Ficha Admisión Pág. 3 |
| RESPUESTAS_ADMISION | `puntaje_asignado` | Puntos correspondientes a la opción elegida | Número | Ninguna | Sí | Entero de 0 a 3 | Ficha Admisión Pág. 3 |
| RESPUESTAS_ADMISION | `dato_adicional` | Valor complementario (ej. nro de hijos/convivientes)| Texto | Ninguna | No | Texto o numérico libre | Ficha Admisión Pág. 3 |
| **ATENCIONES** | `id_atencion` | Identificador único de la consulta clínica | Texto | PK | Sí | Autogenerado `Get(UUID)` único | MER DrawIO |
| ATENCIONES | `id_paciente` | Referencia al paciente atendido | Texto | FK | Sí | Clave foránea PACIENTES | MER DrawIO |
| ATENCIONES | `id_admision` | Referencia a la admisión habilitante | Texto | FK | Sí | Clave foránea ADMISIONES | MER DrawIO (`habilita`) |
| ATENCIONES | `id_usuario_medico` | Profesional médico responsable de consulta | Texto | FK | Sí | Referencia a USUARIOS | MER DrawIO (`atiende`) |
| ATENCIONES | `id_usuario_enfermera`| Profesional de enfermería que tomó signos | Texto | FK | Sí | Referencia a USUARIOS | Flujo oficial Págs. 2 y 7 |
| ATENCIONES | `fecha_atencion` | Fecha de la consulta | Fecha | Ninguna | Sí | Fecha válida $\le Get(CurrentDate)$ | MER DrawIO |
| ATENCIONES | `hora_inicio` | Hora de ingreso a consultorio | Hora | Ninguna | Sí | Hora válida | Tiempos de atención Pág. 1 |
| ATENCIONES | `hora_fin` | Hora de egreso de consultorio | Hora | Ninguna | No | Hora $\ge$ hora_inicio | Tiempos de atención Pág. 1 |
| ATENCIONES | `es_reconsulta` | Indicador si es primera vez o reconsulta | Número | Ninguna | Sí | Booleano (1: Reconsulta / 0: Primera vez) | Flujo oficial Pág. 2 |
| ATENCIONES | `peso_kg` | Peso corporal en kilogramos | Número | Ninguna | Sí | Rango válido: 1.0 a 300.0 kg | Ficha Médica Pág. 7 |
| ATENCIONES | `talla_cm` | Talla o estatura en centímetros | Número | Ninguna | Sí | Rango válido: 20.0 a 250.0 cm | Ficha Médica Pág. 7 |
| ATENCIONES | `imc` | Índice de Masa Corporal | Cálculo | Ninguna | Sí | `Round(peso_kg / ((talla_cm / 100) ^ 2); 2)` | Ficha Médica Pág. 7 |
| ATENCIONES | `imc_clasificacion` | Interpretación diagnóstica del IMC | Cálculo | Ninguna | Sí | `Case(imc < 18.5; "Bajo peso"; imc < 25; "Normal"; imc < 30; "Sobrepeso"; "Obesidad")` | Buenas prácticas clínicas |
| ATENCIONES | `pa_sistolica` | Presión Arterial Sistólica (mmHg) | Número | Ninguna | Sí | Rango válido: 40 a 260 | Ficha Médica Pág. 7 |
| ATENCIONES | `pa_diastolica` | Presión Arterial Diastólica (mmHg) | Número | Ninguna | Sí | Rango válido: 20 a 160 | Ficha Médica Pág. 7 |
| ATENCIONES | `presion_arterial_txt`| Formato clínico unificado PA | Cálculo | Ninguna | Sí | `pa_sistolica & "/" & pa_diastolica & " mmHg"` | MER DrawIO |
| ATENCIONES | `temperatura_c` | Temperatura corporal en grados Celsius | Número | Ninguna | Sí | Rango válido: 34.0 a 43.0 °C | Ficha Médica Pág. 7 |
| ATENCIONES | `fc_lpm` | Frecuencia Cardíaca (latidos por minuto) | Número | Ninguna | Sí | Rango válido: 30 a 220 lpm | Ficha Médica Pág. 7 |
| ATENCIONES | `fr_rpm` | Frecuencia Respiratoria (resp. por minuto) | Número | Ninguna | Sí | Rango válido: 8 a 60 rpm | Ficha Médica Pág. 7 |
| ATENCIONES | `spo2_porcentaje` | Saturación de Oxígeno arterial ($SpO_2$) | Número | Ninguna | No | Rango válido: 50 a 100 % | Ficha Médica Pág. 7 |
| ATENCIONES | `glicemia_mgdl` | Glicemia capilar en ayunas o al azar | Número | Ninguna | No | Rango válido: 20 a 600 mg/dL | Ficha Médica Pág. 7 |
| ATENCIONES | `motivo_consulta` | Razón principal por la que asiste el paciente| Texto | Ninguna | Sí | No vacío | Ficha Médica Pág. 7 |
| ATENCIONES | `procedimiento_consulta`| Examen físico, hallazgos y procedimiento | Texto | Ninguna | Sí | No vacío | Ficha Médica Pág. 7 |
| ATENCIONES | `diagnostico` | Impresión diagnóstica o diagnóstico definitivo| Texto | Ninguna | Sí | No vacío | Ficha Médica Pág. 7 |
| ATENCIONES | `requiere_derivacion` | Indicador si amerita derivación multidisciplinaria| Número | Ninguna | Sí | Booleano (1: Sí / 0: No) | Flujo oficial Pág. 2 |
| ATENCIONES | `paciente_acepta_derivacion`| Consentimiento del paciente a ser derivado | Número | Ninguna | No | Booleano (1: Sí / 0: No) | Flujo oficial Pág. 2 |
| ATENCIONES | `indicaciones_generales`| Recomendaciones no farmacológicas al paciente | Texto | Ninguna | No | Texto libre | Carta Técnica Pág. 1 |
| **ANTECEDENTES_PATOLOGICOS**| `id_antecedente` | Identificador del antecedente en catálogo | Texto | PK | Sí | Autogenerado `Get(UUID)` único | MER DrawIO |
| ANTECEDENTES_PATOLOGICOS | `nombre_patologia`| Nombre de la enfermedad (HTA, Asma, etc.) | Texto | Ninguna | Sí | No vacío, único | Ficha Médica Pág. 7 |
| ANTECEDENTES_PATOLOGICOS | `categoria_patologia`| Clasificación (Cardiovascular, Metabólica, etc.)| Texto | Ninguna | No | Lista de valores | Organización clínica |
| **PACIENTES_ANTECEDENTES** | `id_paciente_ant` | Identificador del vínculo histórico | Texto | PK | Sí | Autogenerado `Get(UUID)` único | Normalización M:N |
| PACIENTES_ANTECEDENTES | `id_paciente` | Referencia al paciente portador | Texto | FK | Sí | Clave foránea PACIENTES | Normalización M:N |
| PACIENTES_ANTECEDENTES | `id_antecedente` | Referencia a la patología | Texto | FK | Sí | Clave foránea ANTECEDENTES | Normalización M:N |
| PACIENTES_ANTECEDENTES | `descripcion_detalle`| Detalle si seleccionó "Otros" o especificación| Texto | Ninguna | No | Obligatorio si es patología tipo "Otro" | **Recomendación Carta Pág. 1** |
| PACIENTES_ANTECEDENTES | `anio_diagnostico` | Año aproximado en que se diagnosticó | Número | Ninguna | No | Año válido | Historial clínico |
| PACIENTES_ANTECEDENTES | `en_tratamiento` | Indica si recibe tratamiento continuo | Número | Ninguna | Sí | Booleano (1 / 0) | Ficha Compromiso Pág. 5 |
| **ALERGIAS_CATALOGO** | `id_alergia_cat` | Identificador de la sustancia alergénica | Texto | PK | Sí | Autogenerado `Get(UUID)` único | Normalización M:N |
| ALERGIAS_CATALOGO | `sustancia_alergica`| Denominación (Penicilina, Ibuprofeno, etc.)| Texto | Ninguna | Sí | No vacío, único | Ficha Médica Pág. 7 |
| ALERGIAS_CATALOGO | `tipo_sustancia` | Clasificación: "Medicamento", "Alimento", "Otro"| Texto | Ninguna | Sí | Lista de valores | Ficha Compromiso Pág. 5 |
| **PACIENTES_ALERGIAS** | `id_paciente_alergia`| Identificador de la alergia en el paciente | Texto | PK | Sí | Autogenerado `Get(UUID)` único | MER DrawIO (`ALERGIAS`) |
| PACIENTES_ALERGIAS | `id_paciente` | Referencia al paciente alérgico | Texto | FK | Sí | Clave foránea PACIENTES | Relación PACIENTES |
| PACIENTES_ALERGIAS | `id_alergia_cat` | Referencia al catálogo de sustancias | Texto | FK | Sí | Clave foránea ALERGIAS_CATALOGO | Catálogo |
| PACIENTES_ALERGIAS | `severidad` | Grado de severidad de la reacción | Texto | Ninguna | Sí | Lista: "Leve", "Moderada", "Grave / Anafilaxia" | MER DrawIO |
| PACIENTES_ALERGIAS | `reaccion` | Manifestación clínica observada (Urticaria, etc.)| Texto | Ninguna | Sí | No vacío | MER DrawIO |
| **RECETAS** | `id_receta` | Identificador único de la prescripción médica| Texto | PK | Sí | Autogenerado `Get(UUID)` único | Arquitectura prescripción |
| RECETAS | `id_atencion` | Referencia a la consulta médica origen | Texto | FK | Sí | Clave foránea ATENCIONES (Único 1:1) | Relación ATENCIONES |
| RECETAS | `fecha_receta` | Fecha de emisión de la receta | Fecha | Ninguna | Sí | Autointroducir fecha | Trazabilidad médica |
| RECETAS | `autorizado_dispensacion`| Califica para despacho gratuito interno | Número | Ninguna | Sí | Booleano derivado de Admisión o Excepción | Flujo oficial Pág. 2 |
| RECETAS | `estado_dispensacion`| Estado del surtido en farmacia | Texto | Ninguna | Sí | Lista: "Pendiente", "Despachada Total", "Despachada Parcial", "No Autorizada" | Control farmacia |
| **DETALLE_RECETA** | `id_detalle_receta` | Identificador del renglón de prescripción | Texto | PK | Sí | Autogenerado `Get(UUID)` único | Arquitectura prescripción |
| DETALLE_RECETA | `id_receta` | Referencia a la receta cabecera | Texto | FK | Sí | Clave foránea RECETAS | Relación RECETAS |
| DETALLE_RECETA | `id_medicamento` | Fármaco indicado por el médico | Texto | FK | Sí | Clave foránea MEDICAMENTOS | Relación MEDICAMENTOS |
| DETALLE_RECETA | `dosis` | Cantidad por toma (ej. 500 mg, 1 comprimido)| Texto | Ninguna | Sí | No vacío | Prescripción médica |
| DETALLE_RECETA | `frecuencia` | Intervalo de administración (ej. Cada 8 horas)| Texto | Ninguna | Sí | No vacío | Prescripción médica |
| DETALLE_RECETA | `duracion_dias` | Tiempo del tratamiento en días (ej. 5 días) | Número | Ninguna | Sí | Entero > 0 | Prescripción médica |
| DETALLE_RECETA | `cantidad_prescrita` | Total de unidades solicitadas | Número | Ninguna | Sí | Entero > 0 | Prescripción médica |
| DETALLE_RECETA | `cantidad_despachada`| Total de unidades efectivamente entregadas | Número | Ninguna | Sí | Entero $\le$ cantidad_prescrita | Kardex farmacia |
| DETALLE_RECETA | `indicaciones_uso` | Instrucciones específicas al paciente | Texto | Ninguna | No | Texto libre | Prescripción médica |
| **MEDICAMENTOS** | `id_medicamento` | Identificador del producto farmacéutico | Texto | PK | Sí | Autogenerado `Get(UUID)` único | MER DrawIO |
| MEDICAMENTOS | `id_categoria` | Referencia a la categoría terapéutica | Texto | FK | Sí | Clave foránea CATEGORIAS_MED | MER DrawIO (`clasifica`) |
| MEDICAMENTOS | `nombre_generico` | Denominación Común Internacional (DCI) | Texto | Ninguna | Sí | No vacío, único | MER DrawIO |
| MEDICAMENTOS | `nombre_comercial`| Nombre de fantasía o marca si aplica | Texto | Ninguna | No | Opcional | Control farmacéutico |
| MEDICAMENTOS | `forma_farmaceutica`| Presentación (Comprimido, Jarabe, Ampolla, etc.)| Texto | Ninguna | Sí | Lista de valores | MER DrawIO |
| MEDICAMENTOS | `concentracion` | Potencia activa (ej. 500 mg, 100 mg/5ml) | Texto | Ninguna | Sí | No vacío | MER DrawIO |
| MEDICAMENTOS | `stock_minimo_alerta`| Umbral mínimo para aviso de reposición | Número | Ninguna | Sí | Entero $\ge 0$ | Gestión de abastecimiento |
| MEDICAMENTOS | `stock_total_actual` | Existencias consolidadas en todos los lotes| Sumario / Cálculo| Ninguna | Sí | Suma de `LOTES::stock_actual` | MER DrawIO |
| **CATEGORIAS_MED** | `id_categoria` | Identificador de categoría farmacológica | Texto | PK | Sí | Autogenerado `Get(UUID)` único | MER DrawIO |
| CATEGORIAS_MED | `nombre_categoria` | Nombre (Analgésicos, Antibióticos, etc.) | Texto | Ninguna | Sí | No vacío, único | MER DrawIO |
| **LOTES** | `id_lote` | Identificador del lote físico en depósito | Texto | PK | Sí | Autogenerado `Get(UUID)` único | MER DrawIO |
| LOTES | `id_medicamento` | Referencia al medicamento matriz | Texto | FK | Sí | Clave foránea MEDICAMENTOS | MER DrawIO (`contiene`) |
| LOTES | `numero_lote` | Código de lote impreso por el laboratorio | Texto | Ninguna | Sí | No vacío | MER DrawIO |
| LOTES | `fecha_vencimiento` | Fecha de expiración del lote | Fecha | Ninguna | Sí | Fecha válida | MER DrawIO |
| LOTES | `stock_inicial` | Cantidad ingresada al recibir el lote | Número | Ninguna | Sí | Entero > 0 | Control kardex |
| LOTES | `stock_actual` | Cantidad física disponible en estantería | Número | Ninguna | Sí | Entero $\ge 0$ | MER DrawIO |
| LOTES | `estado_lote` | Condición del lote para dispensación | Cálculo | Ninguna | Sí | `Case(stock_actual = 0; "Agotado"; fecha_vencimiento < Get(CurrentDate); "Vencido"; fecha_vencimiento < Get(CurrentDate) + 30; "Por Vencer"; "Disponible")` | Buenas prácticas farmacéuticas |
| **MOVIMIENTOS_INVENTARIO**| `id_movimiento` | Identificador de la transacción de kardex | Texto | PK | Sí | Autogenerado `Get(UUID)` único | MER DrawIO |
| MOVIMIENTOS_INVENTARIO | `id_lote` | Lote físico que sufre el movimiento | Texto | FK | Sí | Clave foránea LOTES | MER DrawIO (`afecta`) |
| MOVIMIENTOS_INVENTARIO | `id_detalle_receta` | Detalle de prescripción que motiva la salida | Texto | FK | No | Opcional (solo en salidas por receta) | Trazabilidad médica |
| MOVIMIENTOS_INVENTARIO | `id_usuario` | Persona que ejecuta la transacción física | Texto | FK | Sí | Referencia a USUARIOS | MER DrawIO (`despacha`) |
| MOVIMIENTOS_INVENTARIO | `fecha_movimiento` | Fecha y hora exacta de la operación | Timestamp | Ninguna | Sí | Autointroducir Timestamp actual | MER DrawIO |
| MOVIMIENTOS_INVENTARIO | `tipo_movimiento` | Tipo de transacción en almacén | Texto | Ninguna | Sí | Lista: "Entrada Donación", "Entrada Compra", "Salida Dispensación Consulta", "Salida Procedimiento Enfermería", "Baja Vencimiento", "Ajuste Inventario" | MER DrawIO / Control kardex |
| MOVIMIENTOS_INVENTARIO | `cantidad` | Unidades físicas afectadas | Número | Ninguna | Sí | Entero positivo | MER DrawIO |
| MOVIMIENTOS_INVENTARIO | `observaciones` | Justificación del ajuste o donante | Texto | Ninguna | No | Texto libre | Auditoría |
| **CITAS** | `id_cita` | Identificador único de la cita programada | Texto | PK | Sí | Autogenerado `Get(UUID)` único | MER DrawIO |
| CITAS | `id_paciente` | Referencia al paciente citado | Texto | FK | Sí | Clave foránea PACIENTES | MER DrawIO |
| CITAS | `id_atencion_origen`| Atención previa donde se programó el control| Texto | FK | No | Referencia a ATENCIONES | MER DrawIO (`programa`) |
| CITAS | `id_usuario_profesional`| Profesional con quien se agenda | Texto | FK | Sí | Referencia a USUARIOS | Agenda |
| CITAS | `fecha_programada` | Fecha fijada para la reconsulta | Fecha | Ninguna | Sí | Fecha $\ge Get(CurrentDate)$ | MER DrawIO |
| CITAS | `hora_programada` | Hora prevista | Hora | Ninguna | No | Hora válida | Agenda |
| CITAS | `tipo_cita` | Motivo del agendamiento | Texto | Ninguna | Sí | Lista: "Reconsulta Médica", "Curación / Retiro Puntos", "Control Signos Vitales", "Seguimiento Social" | Flujo oficial Págs. 2 y 5 |
| CITAS | `estado_cita` | Estado de concurrencia | Texto | Ninguna | Sí | Lista: "Pendiente", "Cumplida", "Cancelada", "No Asistió" | MER DrawIO (`estado`) |
| **DERIVACIONES** | `id_derivacion` | Identificador único del expediente derivado | Texto | PK | Sí | Autogenerado `Get(UUID)` único | Flujo oficial Pág. 2 |
| DERIVACIONES | `id_atencion` | Consulta clínica que emite la derivación | Texto | FK | Sí | Clave foránea ATENCIONES | Flujo oficial Pág. 2 |
| DERIVACIONES | `id_paciente` | Referencia al paciente derivado | Texto | FK | Sí | Clave foránea PACIENTES | Flujo oficial Pág. 2 |
| DERIVACIONES | `id_usuario_trabajo_social`| Asistente social asignada al caso | Texto | FK | Sí | Referencia a USUARIOS | Flujo oficial Pág. 2 |
| DERIVACIONES | `fecha_derivacion` | Fecha de apertura de la derivación | Fecha | Ninguna | Sí | Fecha válida | Flujo oficial Pág. 2 |
| DERIVACIONES | `tipo_derivacion` | Clasificación del destino de derivación | Texto | Ninguna | Sí | Lista: "Asistencia Legal", "Terapia Psicológica / Salud Mental", "Atención MRF", "Sugerencia Centro Externo / Tercer Nivel", "No Posible" | Flujo oficial Pág. 2 |
| DERIVACIONES | `motivo_detalle` | Justificación técnica de la derivación | Texto | Ninguna | Sí | No vacío | Flujo oficial Pág. 2 |
| DERIVACIONES | `estado_derivacion`| Situación del caso derivado | Texto | Ninguna | Sí | Lista: "En Proceso", "Canalizado", "Rechazado", "Concluido" | Gestión social |
| **USUARIOS** | `id_usuario` | Identificador único del usuario | Texto | PK | Sí | Autogenerado `Get(UUID)` único | MER DrawIO |
| USUARIOS | `cuenta_filemaker` | Nombre de cuenta de inicio de sesión FileMaker| Texto | AK | Sí | Coincide con `Get(AccountName)` | Seguridad FileMaker |
| USUARIOS | `nombre_completo` | Nombre y apellidos del profesional | Texto | Ninguna | Sí | No vacío | MER DrawIO |
| USUARIOS | `rol` | Perfil de privilegios operativos | Texto | Ninguna | Sí | Lista: "Médico", "Enfermería", "Trabajo Social", "Farmacia", "Administrador" | MER DrawIO / Seguridad |
| USUARIOS | `especialidad` | Especialidad o función clínica asignada | Texto | Ninguna | No | Texto libre | MER DrawIO |
| USUARIOS | `registro_profesional`| Número de matrícula profesional médica/enfermería| Texto | Ninguna | No | Texto alfanumérico | Recetas y sellos |
| USUARIOS | `firma_sello_img` | Imagen digitalizada del sello y firma | Contenedor | Ninguna | No | Imagen para impresión de informes y recetas | Ficha Compromiso Pág. 5 |
| USUARIOS | `activo` | Indicador si la cuenta está habilitada | Número | Ninguna | Sí | Booleano (1: Activo / 0: Inactivo) | Control de acceso |

---

## 5. DIAGRAMA ENTIDAD–RELACIÓN (DER / ERD)

A continuación se presentan los diagramas relacionales estructurados en sintaxis Mermaid estricta y validada. Se incluye un diagrama general del sistema y diagramas modulares para facilitar la inspección detallada.

### 5.1. Diagrama ERD General del Sistema

```mermaid
erDiagram
    PACIENTES ||--o{ COMPROMISOS_ANUALES : "suscribe"
    PACIENTES ||--o{ ADULTOS_AUTORIZADOS : "autoriza_traslado"
    PACIENTES ||--o{ ADMISIONES : "solicita"
    PACIENTES ||--o{ PACIENTES_ANTECEDENTES : "registra"
    PACIENTES ||--o{ PACIENTES_ALERGIAS : "presenta"
    PACIENTES ||--o{ ATENCIONES : "recibe"
    PACIENTES ||--o{ CITAS : "agenda"
    PACIENTES ||--o{ DERIVACIONES : "es_objeto_de"

    ANTECEDENTES_PATOLOGICOS ||--o{ PACIENTES_ANTECEDENTES : "clasifica_patologia"
    ALERGIAS_CATALOGO ||--o{ PACIENTES_ALERGIAS : "especifica_alergeno"

    ADMISIONES ||--o{ RESPUESTAS_ADMISION : "desglosa_puntaje"
    ADMISIONES ||--o{ ATENCIONES : "habilita_consulta"

    ATENCIONES ||--o| RECETAS : "genera_prescripcion"
    ATENCIONES ||--o{ CITAS : "programa_reconsulta"
    ATENCIONES ||--o{ DERIVACIONES : "origina_derivacion"

    RECETAS ||--|{ DETALLE_RECETA : "contiene_lineas"
    MEDICAMENTOS ||--o{ DETALLE_RECETA : "es_prescrito_en"
    CATEGORIAS_MED ||--o{ MEDICAMENTOS : "clasifica_farmacos"
    MEDICAMENTOS ||--o{ LOTES : "contiene_lotes"
    LOTES ||--o{ MOVIMIENTOS_INVENTARIO : "es_afectado_por"
    DETALLE_RECETA ||--o{ MOVIMIENTOS_INVENTARIO : "se_descarga_en"

    USUARIOS ||--o{ ADMISIONES : "evalua_social"
    USUARIOS ||--o{ ATENCIONES : "brinda_atencion_medica"
    USUARIOS ||--o{ ATENCIONES : "toma_signos_enfermeria"
    USUARIOS ||--o{ COMPROMISOS_ANUALES : "recibe_y_sella"
    USUARIOS ||--o{ MOVIMIENTOS_INVENTARIO : "despacha_farmacia"
    USUARIOS ||--o{ DERIVACIONES : "atiende_trabajo_social"

    PACIENTES {
        string id_paciente PK
        string nombres
        string primer_apellido
        string segundo_apellido
        string ci_numero
        date fecha_nacimiento
        string barrio_zona
        string telefono_contacto
    }

    COMPROMISOS_ANUALES {
        string id_compromiso PK
        string id_paciente FK
        int gestion_anio
        date fecha_firma
        string tutor_nombre
        blob firma_digital_paciente
    }

    ADULTOS_AUTORIZADOS {
        string id_adulto_aut PK
        string id_paciente FK
        string nombre_completo
        string ci_numero
        string parentesco
    }

    ADMISIONES {
        string id_admision PK
        string id_paciente FK
        date fecha_admision
        int puntaje_social_total
        string resultado_categoria
        int es_urgencia
    }

    RESPUESTAS_ADMISION {
        string id_respuesta PK
        string id_admision FK
        int numero_pregunta
        string texto_opcion
        int puntaje_asignado
    }

    ATENCIONES {
        string id_atencion PK
        string id_paciente FK
        string id_admision FK
        date fecha_atencion
        float peso_kg
        float talla_cm
        float imc
        string presion_arterial_txt
        float temperatura_c
        string motivo_consulta
        string diagnostico
    }

    RECETAS {
        string id_receta PK
        string id_atencion FK
        date fecha_receta
        int autorizado_dispensacion
    }

    DETALLE_RECETA {
        string id_detalle_receta PK
        string id_receta FK
        string id_medicamento FK
        string dosis
        int cantidad_prescrita
        int cantidad_despachada
    }

    MEDICAMENTOS {
        string id_medicamento PK
        string id_categoria FK
        string nombre_generico
        string forma_farmaceutica
        string concentracion
    }

    LOTES {
        string id_lote PK
        string id_medicamento FK
        string numero_lote
        date fecha_vencimiento
        int stock_actual
    }

    MOVIMIENTOS_INVENTARIO {
        string id_movimiento PK
        string id_lote FK
        string id_detalle_receta FK
        string tipo_movimiento
        int cantidad
        timestamp fecha_movimiento
    }

    DERIVACIONES {
        string id_derivacion PK
        string id_atencion FK
        string id_paciente FK
        string tipo_derivacion
        string estado_derivacion
    }

    USUARIOS {
        string id_usuario PK
        string cuenta_filemaker
        string nombre_completo
        string rol
        string especialidad
    }
```

---

### 5.2. Diagramas ERD por Módulos Específicos

#### Módulo A: Admisión, Consentimiento Anual y Protección de Menores

```mermaid
erDiagram
    PACIENTES ||--o{ COMPROMISOS_ANUALES : "firma_anualmente"
    PACIENTES ||--o{ ADULTOS_AUTORIZADOS : "delega_acompaniante"
    PACIENTES ||--o{ ADMISIONES : "evaluado_en"
    ADMISIONES ||--o{ RESPUESTAS_ADMISION : "contiene_respuestas"
    USUARIOS ||--o{ ADMISIONES : "evalua"
    USUARIOS ||--o{ COMPROMISOS_ANUALES : "certifica"

    PACIENTES {
        string id_paciente PK
        string nombre_completo
        string ci_numero
        int edad_anios
        int es_menor_edad
        string barrio_zona
    }

    COMPROMISOS_ANUALES {
        string id_compromiso PK
        string id_paciente FK
        int gestion_anio
        string tutor_nombre
        string tutor_ci
        string tutor_telefono
        blob firma_digital_paciente
        string recibido_por_usuario FK
    }

    ADULTOS_AUTORIZADOS {
        string id_adulto_aut PK
        string id_paciente FK
        string nombre_completo
        string ci_numero
        string parentesco
    }

    ADMISIONES {
        string id_admision PK
        string id_paciente FK
        string id_usuario_evaluador FK
        date fecha_admision
        string tipo_admision
        int puntaje_social_total
        string resultado_categoria
        int es_urgencia
        string criterio_ingreso_directo
        int bloque_a_vulnerabilidad
    }

    RESPUESTAS_ADMISION {
        string id_respuesta PK
        string id_admision FK
        int numero_pregunta
        string texto_opcion
        int puntaje_asignado
    }
```

#### Módulo B: Atención Clínica, Signos Vitales y Antecedentes

```mermaid
erDiagram
    PACIENTES ||--o{ ATENCIONES : "recibe_consulta"
    PACIENTES ||--o{ PACIENTES_ANTECEDENTES : "padece"
    PACIENTES ||--o{ PACIENTES_ALERGIAS : "sufre_de"
    ANTECEDENTES_PATOLOGICOS ||--o{ PACIENTES_ANTECEDENTES : "agrupa"
    ALERGIAS_CATALOGO ||--o{ PACIENTES_ALERGIAS : "especifica"
    ADMISIONES ||--o{ ATENCIONES : "habilita"
    USUARIOS ||--o{ ATENCIONES : "atiende_medico"
    USUARIOS ||--o{ ATENCIONES : "asiste_enfermera"

    ATENCIONES {
        string id_atencion PK
        string id_paciente FK
        string id_admision FK
        string id_usuario_medico FK
        string id_usuario_enfermera FK
        date fecha_atencion
        float peso_kg
        float talla_cm
        float imc
        string presion_arterial_txt
        float temperatura_c
        int fc_lpm
        int fr_rpm
        int spo2_porcentaje
        float glicemia_mgdl
        string motivo_consulta
        string procedimiento_consulta
        string diagnostico
        int requiere_derivacion
    }

    PACIENTES_ANTECEDENTES {
        string id_paciente_ant PK
        string id_paciente FK
        string id_antecedente FK
        string descripcion_detalle
        int en_tratamiento
    }

    PACIENTES_ALERGIAS {
        string id_paciente_alergia PK
        string id_paciente FK
        string id_alergia_cat FK
        string severidad
        string reaccion
    }
```

#### Módulo C: Farmacia, Prescripción y Control de Lotes (Kardex FEFO)

```mermaid
erDiagram
    ATENCIONES ||--o| RECETAS : "prescribe"
    RECETAS ||--|{ DETALLE_RECETA : "desglosa_farmacos"
    CATEGORIAS_MED ||--o{ MEDICAMENTOS : "clasifica"
    MEDICAMENTOS ||--o{ DETALLE_RECETA : "indicado_en"
    MEDICAMENTOS ||--o{ LOTES : "posee_lotes"
    LOTES ||--o{ MOVIMIENTOS_INVENTARIO : "modifica_existencia"
    DETALLE_RECETA ||--o{ MOVIMIENTOS_INVENTARIO : "origina_salida"
    USUARIOS ||--o{ MOVIMIENTOS_INVENTARIO : "responsable_despacho"

    RECETAS {
        string id_receta PK
        string id_atencion FK
        date fecha_receta
        int autorizado_dispensacion
        string estado_dispensacion
    }

    DETALLE_RECETA {
        string id_detalle_receta PK
        string id_receta FK
        string id_medicamento FK
        string dosis
        string frecuencia
        int duracion_dias
        int cantidad_prescrita
        int cantidad_despachada
    }

    LOTES {
        string id_lote PK
        string id_medicamento FK
        string numero_lote
        date fecha_vencimiento
        int stock_actual
        string estado_lote
    }

    MOVIMIENTOS_INVENTARIO {
        string id_movimiento PK
        string id_lote FK
        string id_detalle_receta FK
        string id_usuario FK
        string tipo_movimiento
        int cantidad
        timestamp fecha_movimiento
    }
```

---

## 6. ATERRIZAJE TÉCNICO A CLARIS FILEMAKER

### 6.1. Arquitectura del Gráfico de Relaciones: Tablas Base vs. Ocurrencias de Tabla (TOGs)

Para asegurar un rendimiento óptimo, evitar bloqueos de registro y eliminar bucles relacionales no deseados, se implementa la arquitectura **Anchor-Buoy (Ancla y Boyas)**. En este patrón, cada Presentación (Layout) se basa exclusivamente en una ocurrencia "Ancla" (prefijo `ENC_` o `GUI_`), y las ocurrencias dependientes ("Boyas") se extienden únicamente hacia la derecha para mostrar datos relacionados en portales o listas desplegables.

#### Principales Grupos de Ocurrencias de Tabla (TOGs):

1. **TOG `PAC_Pacientes` (Ancla para Expediente Maestro y Admisión):**
   - `PAC_Pacientes` (Ancla)
     - `PAC_com__CompromisoVigente` (`PAC_Pacientes::id_paciente = PAC_com::id_paciente` AND `PAC_com::gestion_anio = PAC_Pacientes::g_anio_actual`)
     - `PAC_adu__AdultosAutorizados` (`PAC_Pacientes::id_paciente = PAC_adu::id_paciente`)
     - `PAC_adm__HistorialAdmisiones` (`PAC_Pacientes::id_paciente = PAC_adm::id_paciente`)
     - `PAC_ate__HistorialAtenciones` (`PAC_Pacientes::id_paciente = PAC_ate::id_paciente`)
     - `PAC_pal__Alergias` (`PAC_Pacientes::id_paciente = PAC_pal::id_paciente`)
       - `PAC_pal_ale__Catalogo` (`PAC_pal::id_alergia_cat = PAC_pal_ale::id_alergia_cat`)
     - `PAC_pan__Antecedentes` (`PAC_Pacientes::id_paciente = PAC_pan::id_paciente`)
       - `PAC_pan_ant__Catalogo` (`PAC_pan::id_antecedente = PAC_pan_ant::id_antecedente`)
2. **TOG `ATE_Atenciones` (Ancla para Consultorio Médico y Triaje de Enfermería):**
   - `ATE_Atenciones` (Ancla)
     - `ATE_pac__Paciente` (`ATE_Atenciones::id_paciente = ATE_pac::id_paciente`)
       - `ATE_pac_pal__AlergiasAlerta` (`ATE_pac::id_paciente = ATE_pac_pal::id_paciente`)
       - `ATE_pac_pan__Antecedentes` (`ATE_pac::id_paciente = ATE_pac_pan::id_paciente`)
     - `ATE_adm__Admision` (`ATE_Atenciones::id_admision = ATE_adm::id_admision`)
     - `ATE_rec__Receta` (`ATE_Atenciones::id_atencion = ATE_rec::id_atencion`)
       - `ATE_rec_det__Lineas` (`ATE_rec::id_receta = ATE_rec_det::id_receta`)
         - `ATE_rec_det_med__Medicamento` (`ATE_rec_det::id_medicamento = ATE_rec_det_med::id_medicamento`)
     - `ATE_der__Derivacion` (`ATE_Atenciones::id_atencion = ATE_der::id_atencion`)
     - `ATE_cit__ProximaCita` (`ATE_Atenciones::id_atencion = ATE_cit::id_atencion_origen`)
3. **TOG `FAR_Farmacia` (Ancla para Dispensación y Kardex FEFO):**
   - `FAR_Recetas` (Ancla para Despacho)
     - `FAR_rec_det__Detalles` (`FAR_Recetas::id_receta = FAR_rec_det::id_receta`)
       - `FAR_rec_det_med__Medicamento` (`FAR_rec_det::id_medicamento = FAR_rec_det_med::id_medicamento`)
         - `FAR_rec_det_med_lot__LotesDisponibles` (`FAR_rec_det_med::id_medicamento = FAR_rec_det_med_lot::id_medicamento` AND `FAR_rec_det_med_lot::stock_actual > 0` ORDER BY `fecha_vencimiento ASC`)
     - `FAR_rec_ate__Atencion` (`FAR_Recetas::id_atencion = FAR_rec_ate::id_atencion`)
       - `FAR_rec_ate_pac__Paciente` (`FAR_rec_ate::id_paciente = FAR_rec_ate_pac::id_paciente`)

---

### 6.2. Catálogo de Presentaciones (Layouts) y Portales Principales

| Código Layout | Nombre de la Presentación | Ocurrencia Ancla (Contexto) | Rol de Usuario | Portales y Componentes Clave |
| :--- | :--- | :--- | :--- | :--- |
| `LAY_ADM_BUSQ` | Admisión y Búsqueda de Pacientes | `PAC_Pacientes` | Recepción / Enfermería | Campo de búsqueda global (C.I., nombres, fonética); portal de pacientes coincidentes; botón "Nuevo Paciente", botón "Ingreso Emergencia Rápido". |
| `LAY_ADM_FICHA`| Ficha de Admisión y Triaje Social | `ADM_Admisiones` | Recepción / Enfermería | Panel de 12 preguntas con selector de radio button interactivo; panel lateral con cálculo instantáneo de puntaje total y estrato resultante; switch "Admisión Especial". |
| `LAY_LEG_COMP` | Autorización y Compromiso Anual | `PAC_Pacientes` | Enfermería / Paciente | Layout adaptado para iPad (FileMaker Go); portal de `PAC_adu__AdultosAutorizados`; campo contenedor con script trigger para captura de firma táctil (`Insert from Device`). |
| `LAY_ENF_TRIA` | Triaje de Signos Vitales | `ATE_Atenciones` | Enfermería | Formulario de captura rápida de Somatometría; visualización de IMC dinámico con barra de color; panel de selección rápida de Alergias conocidas (alertas en rojo). |
| `LAY_MED_CONS` | Consultorio Médico General | `ATE_Atenciones` | Médico (Dr. Javier) | Dashboard clínico: Resumen superior de signos vitales y alertas de alergias; historial de consultas previas en portal colapsable; área de diagnóstico y procedimiento; portal de prescripción de medicamentos con validación social. |
| `LAY_FAR_DISP` | Módulo de Dispensación y Farmacia| `FAR_Recetas` | Farmacia / Enfermería | Bandeja de recetas pendientes autorizadas; portal de líneas de fármacos; selector de Lotes activos ordenados por vencimiento (FEFO); botón de confirmación de despacho. |
| `LAY_SOC_DERI` | Asistencia Social y Derivaciones | `DER_Derivaciones` | Asistente Social | Bandeja de casos derivados desde consultorio; formulario confidencial de seguimiento; selector de tipo de resolución (Legal, Terapia, MRF, Centro Externo). |
| `LAY_INV_KARD` | Control de Stock y Lotes | `LOT_Lotes` | Administrador / Farmacia | Matriz de existencias, semáforo de fechas de vencimiento (< 30 días, vencidos), historial de movimientos de entrada y salida. |

---

### 6.3. Catálogo de Guiones (Scripts) y Disparadores (Script Triggers)

#### Guion 1: `GUI_Admision_CalcularPuntajeYResultado`
- **Disparador:** `OnObjectModify` en cada selector de respuesta del cuestionario de 12 preguntas en `LAY_ADM_FICHA`.
- **Qué Valida:** Que el valor ingresado esté entre 0 y 3 puntos según el baremo de la pregunta.
- **Acciones y Registros Modificados:** Sumariza los registros de `RESPUESTAS_ADMISION` vinculados a la `id_admision` actual. Escribe el valor en `ADMISIONES::puntaje_social_total`. Evalúa las reglas de corte y actualiza `ADMISIONES::resultado_categoria`:
  - Si $\ge 15$: "Consulta Gratuita + Medicamentos según disponibilidad".
  - Si $\ge 7$ y $< 15$: "Consulta Gratuita; Medicamentos por Criterio Médico".
  - Si $< 7$: "Consulta de Orientación y Derivación Externa".
- **Manejo de Errores:** Si faltan preguntas por responder, resalta visualmente los campos vacíos con formato condicional y no emite dictamen definitivo hasta completar el 100% de la evaluación.

#### Guion 2: `GUI_Firma_CapturarFirmaDigitaliPad`
- **Disparador:** Al pulsar el botón "Firmar Compromiso" en FileMaker Go (`LAY_LEG_COMP`).
- **Qué Valida:** Que el paciente esté seleccionado y que, si es menor de edad, los campos `tutor_nombre` y `tutor_ci` estén completos.
- **Acciones y Registros Modificados:** Ejecuta el paso de guion nativo:
  ```filemaker
  Insert from Device [ COMPROMISOS_ANUALES::firma_digital_paciente ; Type: Signature ; Title: "Firma del Paciente o Tutor" ; Prompt: "Autorizo la atención de salud durante la presente gestión" ]
  ```
  Si la captura es exitosa, estampa automáticamente `COMPROMISOS_ANUALES::recibido_por_usuario` con `Get(AccountName)` y la fecha actual.
- **Manejo de Errores:** Si el usuario cancela la pantalla táctil (`Get(LastError) = 1`), no modifica el contenedor y muestra mensaje recordatorio.

#### Guion 3: `GUI_Atencion_IniciarUrgenciaDirecta`
- **Disparador:** Pulsar botón "Atención Inmediata por Emergencia" en pantalla de inicio.
- **Qué Valida:** Nombres mínimos del paciente o asignación de paciente temporal indocumentado.
- **Acciones:** Utiliza una transacción formal de FileMaker (`Open Transaction`):
  1. Crea el registro en `ADMISIONES` con `es_urgencia = 1`, `tipo_admision = "Admisión Especial Directa"`, `criterio_ingreso_directo = "Caso de emergencia"`, `resultado_categoria = "Gratuita + Medicamento"`.
  2. Crea el registro en `ATENCIONES` vinculado a dicha admisión.
  3. Navega de inmediato a `LAY_MED_CONS` o `LAY_ENF_TRIA`.
  4. Ejecuta `Commit Transaction`.
- **Manejo de Errores:** En caso de falla en creación (`Get(LastError) <> 0`), ejecuta `Revert Transaction`, notifica al operador y registra el error en el log del sistema.

#### Guion 4: `GUI_Farmacia_DespacharRecetaFEFO`
- **Disparador:** Pulsar botón "Confirmar Despacho" en `LAY_FAR_DISP`.
- **Qué Valida:**
  - Que la receta tenga `autorizado_dispensacion = 1`.
  - Que cada lote seleccionado tenga `stock_actual >= cantidad_despachada`.
  - Que el lote no esté vencido (`fecha_vencimiento >= Get(CurrentDate)`).
- **Acciones (Transaccional Controlado):**
  ```filemaker
  Open Transaction [ Select ; Isolation Level: Read Committed ]
  Go to Related Record [ Show only related ; From table: FAR_rec_det__Detalles ]
  Loop
    Set Variable [ $id_lote ; Value: ... ]
    Set Variable [ $cant ; Value: FAR_rec_det__Detalles::cantidad_prescrita ]
    # Crear movimiento kardex
    # Actualizar stock en lote
    # Validar errores
  End Loop
  Commit Transaction
  ```
- **Manejo de Errores:** Si algún lote no tiene stock suficiente, aborta toda la operación (`Revert Transaction`), restaura el estado y alerta al usuario qué medicamento específico generó el quiebre de stock.

---

### 6.4. Listas de Valores, Cálculos y Sumarios

- **Listas de Valores del Sistema:**
  - `LV_TiposAdmision`: Regular con Puntaje | Admisión Especial Directa | Excepción Profesional.
  - `LV_CriteriosIngresoDirecto`: Embarazada sin control prenatal | Menor de 5 años | Adulto mayor que vive solo/a | Caso de emergencia | Descompensación | Brote alérgico | Intoxicación | Espasmos | Violencia / Situación familiar Bloque A.
  - `LV_AlergiasComunes`: Penicilinas | Paracetamol | Metamizol | Ibuprofeno | Otros.
  - `LV_AntecedentesComunes`: Hipertenso | Asma | Diabético | Insuficiencia renal | Epiléptico | Anémico | Otros.
  - `LV_SeveridadAlergia`: Leve | Moderada | Severa / Anafilaxia.
  - `LV_TipoMovimientoKardex`: Entrada Donación | Entrada Compra | Salida Dispensación Consulta | Salida Procedimiento Enfermería | Baja Vencimiento | Ajuste Inventario.
  - `LV_TiposDerivacion`: Legal | Terapia Psicológica / Salud Mental | Atención en MRF | Sugerencia a Centro Externo / Tercer Nivel.
- **Campos de Cálculo Fundamentales:**
  - `PACIENTES::c_edad`: `Year(Get(CurrentDate)) - Year(fecha_nacimiento) - (Get(CurrentDate) < Date(Month(fecha_nacimiento); Day(fecha_nacimiento); Year(Get(CurrentDate))))`
  - `ATENCIONES::c_imc`: `Round(peso_kg / ((talla_cm / 100) * (talla_cm / 100)); 2)`
  - `COMPROMISOS_ANUALES::c_es_vigente`: `If(gestion_anio = Year(Get(CurrentDate)); 1; 0)`
  - `LOTES::c_estado_lote`: `Case(stock_actual <= 0; "Agotado"; fecha_vencimiento < Get(CurrentDate); "Vencido"; fecha_vencimiento <= Get(CurrentDate) + 30; "Por Vencer (<30d)"; "Disponible")`

---

### 6.5. Seguridad, Privilegios y Control de Acceso a Nivel de Registro (RLS)

Se configuran **Conjuntos de Privilegios (Privilege Sets)** específicos en Claris FileMaker para aislar estrictamente los roles operativos:

1. `[Admin_Total]`: Acceso total para mantenimiento de arquitectura y configuración de baremos.
2. `[Rol_Medico]`:
   - *Registros ATENCIONES:* Crear, editar y ver todas las consultas.
   - *Registros RECETAS y DERIVACIONES:* Crear y editar.
   - *Registros ADMISIONES y COMPROMISOS:* Solo lectura (no puede alterar el puntaje social ni los datos del tutor).
   - *Registros LOTES e INVENTARIO:* Solo lectura (puede ver qué fármacos existen pero no modificar existencias ni dar de baja lotes).
3. `[Rol_Enfermeria_Admision]`:
   - *Registros PACIENTES, COMPROMISOS, ADMISIONES:* Crear y editar.
   - *Registros ATENCIONES (Signos Vitales):* Puede editar los campos de somatometría y signos vitales; los campos de diagnóstico, procedimiento médico e indicaciones quedan **bloqueados para edición** mediante validación por cálculo: `Get(AccountPrivilegeSetName) = "[Rol_Medico]"`.
   - *Registros MOVIMIENTOS_INVENTARIO:* Permitida la creación en modalidad de dispensación.
4. `[Rol_Trabajo_Social]`:
   - *Registros DERIVACIONES:* Acceso completo a los expedientes derivados y notas confidenciales.
   - *Registros ATENCIONES y PACIENTES:* Solo lectura de datos demográficos y diagnóstico general. Registros clínicos internos no editables.

#### Política de Eliminación e Integridad Referencial:
- **Prohibición Total de Borrado en Cascada en Tablas Maestras:** Está estrictamente prohibido marcar la casilla "Eliminar registros relacionados" en las relaciones desde `PACIENTES` hacia `ATENCIONES`, `COMPROMISOS_ANUALES` o `RECETAS`. El borrado accidental de un paciente destruiría su historial médico legal.
- **Borrado Lógico (Soft Delete):** Para registros que requieran anularse, se utiliza un campo `registro_activo` (1/0) y un script que marca el estado como "Anulado", conservando el registro con fines de auditoría médico-legal.
- **Borrado en Cascada Permitido Únicamente en Tablas Débiles/Líneas:** Se autoriza exclusivamente en la relación `RECETAS` $\longrightarrow$ `DETALLE_RECETA` y `ADMISIONES` $\longrightarrow$ `RESPUESTAS_ADMISION`.

---

### 6.6. Estrategia de Migración e Importación de Datos

En caso de contar con bases previas en hojas de cálculo (Excel) o bases planas de FileMaker:

1. **Orden Obligatorio de Importación para Preservar Integridad Referencial:**
   - *Paso 1:* `USUARIOS` (Personal médico y administrativo para mapeo de cuentas).
   - *Paso 2:* `CATEGORIAS_MED` y `MEDICAMENTOS` (Catálogo maestro de insumos).
   - *Paso 3:* `LOTES` (Saldos iniciales de inventario y fechas de vencimiento).
   - *Paso 4:* `ANTECEDENTES_PATOLOGICOS` y `ALERGIAS_CATALOGO` (Catálogos estándar).
   - *Paso 5:* `PACIENTES` (Datos demográficos limpios, con desduplicación previa por C.I. y nombres).
   - *Paso 6:* `ADULTOS_AUTORIZADOS` (Acompañantes de menores vinculados por ID de paciente).
   - *Paso 7:* `COMPROMISOS_ANUALES` (Consentimientos históricos digitalizados).
   - *Paso 8:* `ADMISIONES` y `RESPUESTAS_ADMISION`.
   - *Paso 9:* `ATENCIONES` (Histórico clínico, vinculado a Pacientes y Admisiones).
   - *Paso 10:* `RECETAS` y `MOVIMIENTOS_INVENTARIO` (Histórico de despachos).
2. **Detección y Tratamiento de Duplicados e Inconsistencias:**
   - Búsqueda previa de duplicados mediante un guion que concatena `Lowe(Trim(nombres)) & "_" & Lower(Trim(primer_apellido)) & "_" & fecha_nacimiento`.
   - Si no existe número de C.I., el sistema de migración asigna un prefijo temporal `TEMP-YYYYMMDD-Correlativo`.
   - Los registros de atención sin paciente asociado se segregan a una tabla temporal de cuarentena para auditoría manual previa a la carga en producción.

---

## 7. MATRIZ DE TRAZABILIDAD DE REQUISITOS

La siguiente matriz vincula cada requisito funcional de negocio y clínico con su fuente documental, las entidades que lo soportan y los componentes de implementación previstos en Claris FileMaker:

| N° | Requisito Funcional / Clínico | Fuente Documental | Entidades de Soporte | Implementación en Claris FileMaker |
| :---: | :--- | :--- | :--- | :--- |
| **RF-01** | Registro demográfico rápido y búsqueda fonética para evitar duplicidad de historiales | Carta Técnica Pág. 1 / Ficha Admisión Pág. 3 | `PACIENTES` | Presentación `LAY_ADM_BUSQ`; cálculo indexado `nombre_completo`; guion de validación de C.I. previo al guardado. |
| **RF-02** | Evaluación socioeconómica (12 preguntas) con cálculo de puntaje (0-26) y estratificación | Ficha Admisión Págs. 3 y 4 / HTML | `ADMISIONES`, `RESPUESTAS_ADMISION` | Presentación `LAY_ADM_FICHA`; portal de preguntas; guion disparador `GUI_Admision_CalcularPuntajeYResultado`. |
| **RF-03** | Admisión especial para emergencias, menores de 5 años, embarazadas y vulnerabilidad | Ficha Especial Pág. 6 / Flujo Pág. 2 | `ADMISIONES` | Botón "Ingreso Emergencia" en `LAY_ADM_BUSQ`; guion transaccional `GUI_Atencion_IniciarUrgenciaDirecta`. |
| **RF-04** | Formalización de autorización anual y delegación de traslado para menores de 18 años | Ficha Compromiso Pág. 5 | `COMPROMISOS_ANUALES`, `ADULTOS_AUTORIZADOS` | Presentación `LAY_LEG_COMP` optimizada para iPad; paso de guion `Insert from Device [Signature]`; portal de adultos autorizados. |
| **RF-05** | Captura completa de signos vitales, somatometría y cálculo de IMC dinámico | Ficha Médica Pág. 7 | `ATENCIONES` | Presentación `LAY_ENF_TRIA`; cálculo automático de `ATENCIONES::c_imc` y clasificación por formato condicional semafórico. |
| **RF-06** | Registro de antecedentes patológicos con opción "Otros" y gestión de alergias críticas | Ficha Médica Pág. 7 / Carta Pág. 1 | `PACIENTES_ANTECEDENTES`, `PACIENTES_ALERGIAS`, catálogos | Portales en `LAY_MED_CONS` con casillas de verificación rápida; banner emergente rojo de alerta si el paciente tiene alergias graves. |
| **RF-07** | Consulta médica, procedimiento clínico, diagnóstico y prescripción farmacológica | Ficha Médica Pág. 7 / Flujo Pág. 2 | `ATENCIONES`, `RECETAS`, `DETALLE_RECETA` | Presentación `LAY_MED_CONS`; campos de texto enriquecido; portal de receta médica que evalúa automáticamente la categoría de admisión social. |
| **RF-08** | Dispensación de medicamentos con control estricto de lotes y vencimientos (FEFO) | MER DrawIO / Flujo Pág. 2 | `LOTES`, `MOVIMIENTOS_INVENTARIO`, `DETALLE_RECETA` | Presentación `LAY_FAR_DISP`; guion transaccional `GUI_Farmacia_DespacharRecetaFEFO` con validación de stock y caducidad. |
| **RF-09** | Circuito de derivaciones a Asistencia Social, Terapia, MRF o Centros Externos | Flujo oficial Pág. 2 (PNG y PDF) | `DERIVACIONES` | Presentación `LAY_SOC_DERI`; botón "Derivar Paciente" en consulta médica que enruta automáticamente el expediente al buzón de Asistencia Social. |
| **RF-10** | Agendamiento y control de reconsultas médicas y de enfermería | Flujo oficial Pág. 2 / MER DrawIO | `CITAS` | Presentación de calendario / agenda; portal de citas pendientes en el expediente del paciente. |
| **RF-11** | Trazabilidad y auditoría de acciones clínicas y administrativas | Carta Técnica Pág. 1 / Ficha Compromiso | Todas las tablas (Campos de auditoría) | Campos de autointroducción `Get(AccountName)` y `Get(CurrentTimestamp)`; conjunto de privilegios segregados con RLS. |

---

## 8. PLAN DE IMPLEMENTACIÓN POR FASES

Para asegurar una puesta en marcha controlada y sin interrupciones en la atención de los pacientes del Centro Médico, se propone un despliegue en cuatro fases sucesivas:

```mermaid
flowchart LR
    F1["FASE 1: Fundamentos y Maestro de Datos (Semanas 1-2)"] --> F2["FASE 2: Circuito Clínico y Triage (Semanas 3-4)"]
    F2 --> F3["FASE 3: Farmacia y Kardex FEFO (Semanas 5-6)"]
    F3 --> F4["FASE 4: Derivaciones, Reportes y Go-Live (Semanas 7-8)"]
```

1. **Fase 1: Configuración de la Base de Datos y Módulo de Admisión (Semanas 1-2):**
   - Creación de tablas base y campos según el Diccionario de Datos.
   - Definición del Gráfico de Relaciones bajo arquitectura Anchor-Buoy.
   - Diseño del módulo de búsqueda y alta de pacientes (`LAY_ADM_BUSQ`).
   - Implementación de la Ficha de Admisión con cálculo automático de puntaje social (`LAY_ADM_FICHA`).
   - Implementación de la Ficha de Compromiso Anual en iPad con captura de firma digital (`LAY_LEG_COMP`).
2. **Fase 2: Módulo Clínico de Enfermería y Consulta Médica (Semanas 3-4):**
   - Desarrollo de la pantalla de triaje de signos vitales para enfermería (`LAY_ENF_TRIA`) con cálculo automático de IMC.
   - Construcción del consultorio médico integral para el Dr. Javier (`LAY_MED_CONS`).
   - Módulo de antecedentes y alertas automáticas de alergias a medicamentos.
   - Pruebas piloto de tiempos de atención con personal en entorno de pruebas (meta: bajar de 40 a 15 minutos).
3. **Fase 3: Módulo de Farmacia, Prescripción y Control de Lotes (Semanas 5-6):**
   - Módulo de prescripción médica con validación de categoría social del paciente.
   - Configuración de existencias, lotes y vencimientos en farmacia interna.
   - Guiones de dispensación automática bajo criterio FEFO y ajuste transaccional de kardex.
   - Alertas visuales de stock mínimo y productos por vencer.
4. **Fase 4: Módulo de Derivaciones, Reportes, Seguridad y Despliegue (Semanas 7-8):**
   - Módulo para Asistencia Social (`LAY_SOC_DERI`) para seguimiento de casos derivados (Legal, Terapia, MRF, Externo).
   - Reportes estadísticos de epidemiología, atenciones por profesional y consumo de medicamentos.
   - Configuración definitiva de privilegios de usuario y perfiles de acceso en FileMaker Server.
   - Capacitación a usuarios finales (Helen, Dr. Javier, Asistente Social y Administración) y puesta en marcha definitiva (*Go-Live*).

---

## 9. DECISIONES PENDIENTES Y PREGUNTAS CLAVE PARA EL CLIENTE

Las siguientes definiciones deben resolverse con el equipo de dirección y coordinación del centro médico antes de iniciar el desarrollo en FileMaker. Se encuentran priorizadas según su impacto en la arquitectura de datos y el flujo operativo:

### Prioridad Alta (Impacto Directo en Tablas, Relaciones y Flujo Clínico)
1. **Cronología Oficial de la Admisión Social vs. Atención Médica:**
   - *Pregunta:* ¿El paciente debe pasar obligatoriamente por el cuestionario socioeconómico de 12 preguntas antes de ingresar al consultorio médico, o la atención médica general debe brindarse a todos sin excepción y el cuestionario solo se utiliza si el médico decide prescribir medicamentos del centro?
   - *Impacto:* Determina si el estado de admisión es un filtro bloqueante previo a la consulta médica o si es un proceso asíncrono gestionable en paralelo.
2. **Reforma Definitiva del Cuestionario Socioeconómico (Carta Técnica del 27 de agosto):**
   - *Pregunta:* ¿Se retirarán definitivamente las preguntas 10 (Transporte) y 11 (Gasto en medicamentos) y se agregarán formalmente Ocupación y Número de Hijos? De confirmarse, ¿cuál será la nueva escala de puntaje máximo y los nuevos umbrales para gratuidad completa, condicionada y derivación?
   - *Impacto:* Si cambia el puntaje máximo, se debe ajustar la fórmula de cálculo y la lógica de decisión de medicamentos en la tabla `ADMISIONES`.
3. **Flujo y Responsable de la Admisión Especial en Emergencias:**
   - *Pregunta:* ¿Se ratifica que en casos de emergencia clínica el médico atiende de inmediato sin llenar formularios administrativos, delegando la regularización de la Ficha Especial a Enfermería o Trabajo Social tras la estabilización?
   - *Impacto:* Evita sobrecargar al médico en situaciones críticas y ajusta los permisos de edición de la tabla `ADMISIONES`.

### Prioridad Media (Impacto en la Interfaz, Dispositivos y Farmacia)
4. **Infraestructura de Firma Digital en el Centro Médico:**
   - *Pregunta:* ¿Se dispondrá de tabletas iPad con Claris FileMaker Go en el área de recepción/enfermería para la captura de firmas táctiles, o se requiere soporte para tabletas digitalizadoras USB / mouse en computadoras Windows / macOS?
   - *Impacto:* El paso de guion `Insert from Device [Type: Signature]` es exclusivo de FileMaker Go (iOS/iPadOS). Si se utilizan terminales de escritorio (Windows), se requerirá un visor web HTML5 con Canvas JavaScript o un dispositivo de firma Wacom/Topaz.
5. **Modalidad de Alojamiento y Versión de Claris FileMaker:**
   - *Pregunta:* ¿El sistema se alojará en un servidor local (FileMaker Server en red interna física) o en la nube (FileMaker Cloud / VPS en la nube)? ¿Qué versión exacta de FileMaker se utilizará (19, 2023, 2024)?
   - *Impacto:* Determina la compatibilidad de guiones transaccionales nativos (`Open Transaction`, introducido en v19.6/2023) y las políticas de respaldo y seguridad remota.
6. **Criterio de Entrega en Pacientes con Cobertura Condicionada (7 a 14 puntos):**
   - *Pregunta:* Cuando un paciente obtiene entre 7 y 14 puntos, la regla estipula "medicamento solo por criterio del profesional". ¿Se requiere que el médico escriba obligatoriamente una justificación textual en el sistema para habilitar el despacho, o basta con que marque una casilla de verificación?
   - *Impacto:* Validación obligatoria en el guion de emisión de recetas médicas.

### Prioridad Baja (Impacto en Reportes y Parametrización)
7. **Homologación de Diagnósticos (CIE-10):**
   - *Pregunta:* ¿Los diagnósticos médicos se capturarán como texto libre en la Ficha Médica o se desea precargar el catálogo estándar internacional CIE-10 para reportería epidemiológica formal?
   - *Impacto:* Incorporación de una tabla de catálogo de diagnósticos para autocompletado en el consultorio.
8. **Plazo de Advertencia de Lotes Próximos a Vencer:**
   - *Pregunta:* ¿Con cuántos días de anticipación debe activarse la alerta preventiva de vencimiento de lote en el botiquín (30, 60 o 90 días)?
   - *Impacto:* Parámetro de cálculo en el campo `LOTES::c_estado_lote`.

---

*Fin del Documento Técnico.*  
**Entregado y validado en:** `ANALISIS_PROYECTO_FILEMAKER.md`  
**Entorno de Trabajo:** Claris FileMaker Pro / Go / Server — Proyecto Sistema de Enfermería y Centro Médico.
