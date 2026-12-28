# -*- coding: utf-8 -*-
import xml.etree.ElementTree as ET
from xml.dom import minidom

def create_drawio():
    mxfile = ET.Element('mxfile', {'host': 'Electron'})
    
    # =========================================================================
    # PÁGINA 1: MODELO ENTIDAD-RELACIÓN CONCEPTUAL (CHEN)
    # =========================================================================
    diag1 = ET.SubElement(mxfile, 'diagram', {'name': '1. MER Conceptual (Notacion Chen)', 'id': 'dia_mer_chen'})
    model1 = ET.SubElement(diag1, 'mxGraphModel', {
        'dx': '2800', 'dy': '1400', 'grid': '1', 'gridSize': '10', 'guides': '1',
        'tooltips': '1', 'connect': '1', 'arrows': '1', 'fold': '1', 'page': '1',
        'pageScale': '1', 'pageWidth': '3200', 'pageHeight': '1600', 'math': '0', 'shadow': '0'
    })
    root1 = ET.SubElement(model1, 'root')
    ET.SubElement(root1, 'mxCell', {'id': '0'})
    ET.SubElement(root1, 'mxCell', {'id': '1', 'parent': '0'})

    # Helper function for cells
    def add_entity(cell_id, name, x, y, w=180, h=44, fill="#FFFFFF", stroke="#000000"):
        style = f"rounded=0;whiteSpace=wrap;html=1;fontStyle=1;fontSize=13;align=center;verticalAlign=middle;strokeColor={stroke};fillColor={fill};strokeWidth=2.2;"
        c = ET.SubElement(root1, 'mxCell', {'id': cell_id, 'parent': '1', 'style': style, 'value': name, 'vertex': '1'})
        ET.SubElement(c, 'mxGeometry', {'x': str(x), 'y': str(y), 'width': str(w), 'height': str(h), 'as': 'geometry'})

    def add_relation(cell_id, name, x, y, w=130, h=46, fill="#F0F4F8", stroke="#1A3C6E"):
        style = f"rhombus;whiteSpace=wrap;html=1;fontStyle=1;fontSize=11;align=center;verticalAlign=middle;strokeColor={stroke};fillColor={fill};strokeWidth=1.8;"
        c = ET.SubElement(root1, 'mxCell', {'id': cell_id, 'parent': '1', 'style': style, 'value': name, 'vertex': '1'})
        ET.SubElement(c, 'mxGeometry', {'x': str(x), 'y': str(y), 'width': str(w), 'height': str(h), 'as': 'geometry'})

    def add_attribute(cell_id, name, x, y, is_pk=False, is_calc=False, w=120, h=28):
        if is_pk:
            style = "ellipse;whiteSpace=wrap;html=1;fontSize=10;align=center;verticalAlign=middle;strokeColor=#B78103;fillColor=#FFF3D1;strokeWidth=1.8;fontStyle=1;"
            val = f"&lt;u&gt;{name}&lt;/u&gt;"
        elif is_calc:
            style = "ellipse;whiteSpace=wrap;html=1;fontSize=10;align=center;verticalAlign=middle;strokeColor=#1A3C6E;fillColor=#E8F0FE;strokeWidth=1.4;fontStyle=2;strokePattern=dashed;"
            val = name
        else:
            style = "ellipse;whiteSpace=wrap;html=1;fontSize=10;align=center;verticalAlign=middle;strokeColor=#555555;fillColor=#FFFFFF;strokeWidth=1.2;"
            val = name
        c = ET.SubElement(root1, 'mxCell', {'id': cell_id, 'parent': '1', 'style': style, 'value': val, 'vertex': '1'})
        ET.SubElement(c, 'mxGeometry', {'x': str(x), 'y': str(y), 'width': str(w), 'height': str(h), 'as': 'geometry'})

    def add_edge(edge_id, source, target, label="", stroke="#333333", width="1.6"):
        style = f"endArrow=none;html=1;rounded=0;strokeColor={stroke};strokeWidth={width};fontSize=11;fontStyle=1;labelBackgroundColor=#FFFFFF;"
        c = ET.SubElement(root1, 'mxCell', {'id': edge_id, 'parent': '1', 'source': source, 'target': target, 'style': style, 'value': label, 'edge': '1'})
        ET.SubElement(c, 'mxGeometry', {'relative': '1', 'as': 'geometry'})

    # 1. ENTIDADES CONCEPTUALES
    # Pacientes y Admisión (Azul institucional)
    add_entity("ent_pac", "PACIENTES", 450, 480, 200, 48, "#E3F2FD", "#1565C0")
    add_entity("ent_com", "COMPROMISOS_ANUALES", 450, 750, 200, 44, "#E3F2FD", "#1565C0")
    add_entity("ent_adu", "ADULTOS_AUTORIZADOS", 450, 220, 200, 44, "#E3F2FD", "#1565C0")
    add_entity("ent_adm", "ADMISIONES", 820, 480, 180, 48, "#E3F2FD", "#1565C0")
    add_entity("ent_ant", "CATALOGO_ANTECEDENTES", 120, 600, 180, 42, "#EDE7F6", "#512DA8")
    add_entity("ent_ale", "CATALOGO_ALERGIAS", 120, 360, 180, 42, "#EDE7F6", "#512DA8")
    add_entity("ent_usr", "USUARIOS", 950, 140, 170, 44, "#ECEFF1", "#37474F")

    # Atención y Procedimientos Clínicos (Verde asistencial)
    add_entity("ent_ate", "ATENCIONES", 1240, 480, 180, 48, "#E8F5E9", "#2E7D32")
    add_entity("ent_der", "DERIVACIONES", 1240, 750, 170, 42, "#E8F5E9", "#2E7D32")
    add_entity("ent_pro", "PROCEDIMIENTOS_SALA", 1660, 680, 200, 44, "#E8F5E9", "#2E7D32")
    add_entity("ent_con", "CONSUMOS_INSUMO", 2040, 680, 180, 42, "#E8F5E9", "#2E7D32")

    # Farmacia, Prescripción y Lotes FEFO (Ámbar / Naranja / Rojo)
    add_entity("ent_rec", "RECETAS", 1660, 320, 180, 46, "#FFF3E0", "#E65100")
    add_entity("ent_drec", "DETALLE_RECETA", 2040, 320, 180, 44, "#FFF3E0", "#E65100")
    add_entity("ent_des", "DESPACHOS_DOTACION", 1660, 140, 190, 46, "#FFEBEE", "#C62828")
    add_entity("ent_ddes", "DETALLE_DESPACHO", 2040, 140, 180, 44, "#FFEBEE", "#C62828")
    add_entity("ent_art", "ARTICULOS_INVENTARIO", 2480, 320, 200, 48, "#FFF8E1", "#F57F17")
    add_entity("ent_lot", "LOTES", 2480, 520, 180, 48, "#E8F5E9", "#1B5E20")
    add_entity("ent_kar", "TRANSACCIONES_KARDEX", 2480, 750, 190, 46, "#ECEFF1", "#263238")
    add_entity("ent_pro_inv", "PROVEEDORES", 2880, 140, 170, 44, "#E0F2F1", "#00695C")
    add_entity("ent_ing", "INGRESOS_COMPRAS", 2880, 320, 180, 44, "#E0F2F1", "#00695C")

    # 2. RELACIONES (ROMBOS) Y CONEXIONES CON CARDINALIDADES
    # Paciente -> Compromiso
    add_relation("rel_com", "suscribe", 485, 620, 130, 44)
    add_edge("e_p_com", "ent_pac", "rel_com", "(1,1)", width="2")
    add_edge("e_com_c", "rel_com", "ent_com", "(0,N)", width="2")

    # Paciente -> Adultos Autorizados
    add_relation("rel_adu", "autoriza", 485, 340, 130, 44)
    add_edge("e_p_adu", "ent_pac", "rel_adu", "(1,1)", width="2")
    add_edge("e_adu_a", "rel_adu", "ent_adu", "(0,N)", width="2")

    # Paciente -> Antecedentes (N:M resuelta)
    add_relation("rel_ant", "padece", 260, 530, 120, 42)
    add_edge("e_p_ant", "ent_pac", "rel_ant", "(0,N)", width="2")
    add_edge("e_ant_c", "rel_ant", "ent_ant", "(0,N)", width="2")

    # Paciente -> Alergias (N:M resuelta)
    add_relation("rel_ale", "presenta", 260, 420, 120, 42)
    add_edge("e_p_ale", "ent_pac", "rel_ale", "(0,N)", width="2")
    add_edge("e_ale_c", "rel_ale", "ent_ale", "(0,N)", width="2")

    # Paciente -> Admisiones
    add_relation("rel_adm", "solicita", 690, 482, 120, 44)
    add_edge("e_p_adm", "ent_pac", "rel_adm", "(1,1)", width="2")
    add_edge("e_adm_a", "rel_adm", "ent_adm", "(0,N)", width="2")

    # Admisiones -> Atenciones
    add_relation("rel_adm_ate", "habilita", 1040, 482, 130, 44)
    add_edge("e_adm_ate1", "ent_adm", "rel_adm_ate", "(1,1)", width="2")
    add_edge("e_adm_ate2", "rel_adm_ate", "ent_ate", "(0,N)", width="2")

    # Usuarios -> Admisiones & Atenciones
    add_edge("e_u_adm", "ent_usr", "ent_adm", "evalua (0,N)")
    add_edge("e_u_ate", "ent_usr", "ent_ate", "atiende (0,N)")

    # Atenciones -> Derivaciones
    add_relation("rel_der", "deriva", 1270, 620, 110, 40)
    add_edge("e_ate_der1", "ent_ate", "rel_der", "(1,1)", width="2")
    add_edge("e_ate_der2", "rel_der", "ent_der", "(0,1)", width="2")

    # Atenciones -> Procedimientos
    add_relation("rel_ate_pro", "ejecuta_en_sala", 1460, 590, 140, 44)
    add_edge("e_ap1", "ent_ate", "rel_ate_pro", "(1,1)", width="2")
    add_edge("e_ap2", "rel_ate_pro", "ent_pro", "(0,N)", width="2")

    # Procedimientos -> Consumo Insumos
    add_relation("rel_pro_con", "consume", 1890, 680, 110, 42)
    add_edge("e_pc1", "ent_pro", "rel_pro_con", "(1,1)", width="2")
    add_edge("e_pc2", "rel_pro_con", "ent_con", "(1,N)", width="2")

    # Atenciones -> Recetas
    add_relation("rel_ate_rec", "prescribe", 1460, 390, 130, 44)
    add_edge("e_ar1", "ent_ate", "rel_ate_rec", "(1,1)", width="2")
    add_edge("e_ar2", "rel_ate_rec", "ent_rec", "(0,1)", width="2")

    # Recetas -> Detalle Receta
    add_relation("rel_rec_det", "compuesta_por", 1870, 320, 130, 42)
    add_edge("e_rd1", "ent_rec", "rel_rec_det", "(1,1)", width="2")
    add_edge("e_rd2", "rel_rec_det", "ent_drec", "(1,N)", width="2")

    # Recetas -> Despachos (Filtro Social 15-26 o Criterio Médico)
    add_relation("rel_rec_des", "valida_entrega", 1690, 220, 130, 42)
    add_edge("e_rdes1", "ent_rec", "rel_rec_des", "(1,1)", width="2")
    add_edge("e_rdes2", "rel_rec_des", "ent_des", "(0,1)", width="2")

    # Despachos -> Detalle Despacho
    add_relation("rel_des_det", "incluye_lineas", 1870, 140, 130, 42)
    add_edge("e_dd1", "ent_des", "rel_des_det", "(1,1)", width="2")
    add_edge("e_dd2", "rel_des_det", "ent_ddes", "(1,N)", width="2")

    # Detalle Receta & Artículos
    add_edge("e_drec_art", "ent_drec", "ent_art", "indica (1,1):(0,N)")

    # Artículos -> Lotes
    add_relation("rel_art_lot", "fraccionado_en", 2515, 420, 130, 42)
    add_edge("e_al1", "ent_art", "rel_art_lot", "(1,1)", width="2")
    add_edge("e_al2", "rel_art_lot", "ent_lot", "(0,N)", width="2")

    # Lotes -> Detalle Despacho / Consumos (Descargo FEFO)
    add_edge("e_lot_ddes", "ent_lot", "ent_ddes", "abastece_fefo (0,N)", stroke="#C62828", width="2")
    add_edge("e_lot_con", "ent_lot", "ent_con", "descarga (0,N)", stroke="#2E7D32", width="2")

    # Lotes -> Kardex
    add_relation("rel_lot_kar", "registra_kardex", 2515, 630, 130, 42)
    add_edge("e_lk1", "ent_lot", "rel_lot_kar", "(1,1)", width="2")
    add_edge("e_lk2", "rel_lot_kar", "ent_kar", "(0,N)", width="2")

    # Proveedores -> Ingresos -> Lotes
    add_edge("e_prov_ing", "ent_pro_inv", "ent_ing", "abastece (1,1):(0,N)")
    add_edge("e_ing_lot", "ent_ing", "ent_lot", "crea_lote (1,1):(1,N)")

    # =========================================================================
    # PÁGINA 2: MODELO RELACIONAL CLARIS FILEMAKER (3FN) - CROW'S FOOT
    # =========================================================================
    diag2 = ET.SubElement(mxfile, 'diagram', {'name': '2. Modelo Relacional 3FN (FileMaker)', 'id': 'dia_rel_filemaker'})
    model2 = ET.SubElement(diag2, 'mxGraphModel', {
        'dx': '2800', 'dy': '1400', 'grid': '1', 'gridSize': '10', 'guides': '1',
        'tooltips': '1', 'connect': '1', 'arrows': '1', 'fold': '1', 'page': '1',
        'pageScale': '1', 'pageWidth': '3200', 'pageHeight': '1600', 'math': '0', 'shadow': '0'
    })
    root2 = ET.SubElement(model2, 'root')
    ET.SubElement(root2, 'mxCell', {'id': '0'})
    ET.SubElement(root2, 'mxCell', {'id': '1', 'parent': '0'})

    def add_table_entity(tid, title, x, y, w, fields, color="#1565C0"):
        h = 32 + len(fields) * 22
        # Title box
        title_style = f"swimlane;fontStyle=1;align=center;verticalAlign=top;childLayout=stackLayout;horizontal=1;startSize=28;horizontalStack=0;resizeParent=1;resizeParentMax=0;resizeLast=0;collapsible=1;marginBottom=0;html=1;fillColor={color};strokeColor={color};fontColor=#FFFFFF;fontSize=12;"
        c = ET.SubElement(root2, 'mxCell', {'id': tid, 'parent': '1', 'style': title_style, 'value': title, 'vertex': '1'})
        ET.SubElement(c, 'mxGeometry', {'x': str(x), 'y': str(y), 'width': str(w), 'height': str(h), 'as': 'geometry'})
        
        # Field rows
        for idx, (f_name, f_type, is_pk, is_fk, is_calc) in enumerate(fields):
            row_id = f"{tid}_r{idx}"
            bg = "#FFFFFF" if idx % 2 == 0 else "#F7F9FA"
            f_color = "#990000" if is_pk else ("#006600" if is_fk else ("#000088" if is_calc else "#222222"))
            prefix = "[PK] " if is_pk else ("[FK] " if is_fk else ("[CALC] " if is_calc else ""))
            val_text = f"&lt;b&gt;{prefix}{f_name}&lt;/b&gt; : {f_type}"
            row_style = f"text;strokeColor=none;fillColor={bg};align=left;verticalAlign=middle;spacingLeft=6;spacingRight=4;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;html=1;fontSize=11;fontColor={f_color};"
            r = ET.SubElement(root2, 'mxCell', {'id': row_id, 'parent': tid, 'style': row_style, 'value': val_text, 'vertex': '1'})
            ET.SubElement(r, 'mxGeometry', {'y': str(28 + idx * 22), 'width': str(w), 'height': '22', 'as': 'geometry'})

    def add_fk_rel(rel_id, src_id, tgt_id, card_label="1:N", color="#1A3C6E"):
        style = f"edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor={color};strokeWidth=2;fontSize=11;fontStyle=1;labelBackgroundColor=#FFFFFF;endArrow=ERmany;endFill=0;startArrow=ERone;startFill=0;"
        c = ET.SubElement(root2, 'mxCell', {'id': rel_id, 'parent': '1', 'source': src_id, 'target': tgt_id, 'style': style, 'value': card_label, 'edge': '1'})
        ET.SubElement(c, 'mxGeometry', {'relative': '1', 'as': 'geometry'})

    # TABLAS FILEMAKER
    add_table_entity("tbl_pac", "PACIENTES (Ancla)", 50, 400, 240, [
        ("__pk_id_paciente", "Texto (UUID)", True, False, False),
        ("ci_numero", "Texto (Unico)", False, False, False),
        ("nombres", "Texto", False, False, False),
        ("apellidos", "Texto", False, False, False),
        ("fecha_nacimiento", "Fecha", False, False, False),
        ("telefono", "Texto", False, False, False),
        ("c_edad", "Calculo Num", False, False, True),
        ("c_es_menor", "Calculo Bool", False, False, True),
        ("img_foto", "Contenedor (Secure)", False, False, False)
    ], "#1565C0")

    add_table_entity("tbl_com", "COMPROMISOS_ANUALES", 50, 750, 240, [
        ("__pk_id_compromiso", "Texto (UUID)", True, False, False),
        ("_kf_id_paciente", "Texto", False, True, False),
        ("gestion_anio", "Numero", False, False, False),
        ("fecha_firma", "Fecha", False, False, False),
        ("sig_firma_digital", "Contenedor", False, False, False),
        ("c_vigente_sn", "Calculo Bool", False, False, True)
    ], "#1565C0")

    add_table_entity("tbl_adu", "ADULTOS_AUTORIZADOS", 50, 120, 240, [
        ("__pk_id_adulto", "Texto (UUID)", True, False, False),
        ("_kf_id_paciente", "Texto", False, True, False),
        ("nombre_completo", "Texto", False, False, False),
        ("ci_numero", "Texto", False, False, False),
        ("parentesco", "Texto", False, False, False),
        ("telefono_contacto", "Texto", False, False, False)
    ], "#1565C0")

    add_table_entity("tbl_adm", "ADMISIONES", 380, 400, 250, [
        ("__pk_id_admision", "Texto (UUID)", True, False, False),
        ("_kf_id_paciente", "Texto", False, True, False),
        ("_kf_id_usuario", "Texto", False, True, False),
        ("fecha_hora", "Timestamp", False, False, False),
        ("es_urgencia", "Numero (0/1)", False, False, False),
        ("puntaje_social", "Numero (0-26)", False, False, False),
        ("c_clasificacion", "Calculo Estrato", False, False, True)
    ], "#1565C0")

    add_table_entity("tbl_usr", "USUARIOS", 380, 120, 230, [
        ("__pk_id_usuario", "Texto (UUID)", True, False, False),
        ("cuenta_usuario", "Texto", False, False, False),
        ("nombre_completo", "Texto", False, False, False),
        ("rol_sistema", "Texto", False, False, False),
        ("registro_profesional", "Texto", False, False, False)
    ], "#37474F")

    add_table_entity("tbl_ate", "ATENCIONES (Ancla)", 720, 400, 260, [
        ("__pk_id_atencion", "Texto (UUID)", True, False, False),
        ("_kf_id_paciente", "Texto", False, True, False),
        ("_kf_id_admision", "Texto", False, True, False),
        ("_kf_id_medico", "Texto", False, True, False),
        ("fecha_hora", "Timestamp", False, False, False),
        ("peso_kg", "Numero", False, False, False),
        ("talla_cm", "Numero", False, False, False),
        ("presion_art", "Texto", False, False, False),
        ("saturacion_spo2", "Numero", False, False, False),
        ("c_imc", "Calculo Num", False, False, True),
        ("diagnostico_cie10", "Texto", False, False, False),
        ("autoriza_criterio_medico", "Numero (0/1)", False, False, False)
    ], "#2E7D32")

    add_table_entity("tbl_rec", "RECETAS", 1080, 260, 240, [
        ("__pk_id_receta", "Texto (UUID)", True, False, False),
        ("_kf_id_atencion", "Texto", False, True, False),
        ("_kf_id_paciente", "Texto", False, True, False),
        ("fecha_receta", "Fecha", False, False, False),
        ("estado_dispensacion", "Texto", False, False, False),
        ("observaciones", "Texto", False, False, False)
    ], "#E65100")

    add_table_entity("tbl_drec", "DETALLE_RECETA", 1400, 260, 240, [
        ("__pk_id_det_receta", "Texto (UUID)", True, False, False),
        ("_kf_id_receta", "Texto", False, True, False),
        ("_kf_id_articulo", "Texto", False, True, False),
        ("dosis_indicada", "Texto", False, False, False),
        ("frecuencia", "Texto", False, False, False),
        ("cantidad_prescrita", "Numero", False, False, False),
        ("cantidad_entregada", "Numero", False, False, False)
    ], "#E65100")

    add_table_entity("tbl_des", "DESPACHOS_DOTACION", 1080, 50, 250, [
        ("__pk_id_despacho", "Texto (UUID)", True, False, False),
        ("_kf_id_receta", "Texto", False, True, False),
        ("_kf_id_usuario_dispensa", "Texto", False, True, False),
        ("fecha_hora_despacho", "Timestamp", False, False, False),
        ("valida_social_aprobada", "Texto", False, False, False)
    ], "#C62828")

    add_table_entity("tbl_ddes", "DETALLE_DESPACHO", 1400, 50, 250, [
        ("__pk_id_det_despacho", "Texto (UUID)", True, False, False),
        ("_kf_id_despacho", "Texto", False, True, False),
        ("_kf_id_lote", "Texto", False, True, False),
        ("_kf_id_articulo", "Texto", False, True, False),
        ("cantidad_entregada", "Numero", False, False, False),
        ("precio_congelado", "Numero", False, False, False)
    ], "#C62828")

    add_table_entity("tbl_art", "ARTICULOS_INVENTARIO", 1750, 260, 250, [
        ("__pk_id_articulo", "Texto (UUID)", True, False, False),
        ("codigo_barras", "Texto", False, False, False),
        ("nombre_generico", "Texto", False, False, False),
        ("nombre_comercial", "Texto", False, False, False),
        ("concentracion", "Texto", False, False, False),
        ("unidad_dispensacion", "Texto", False, False, False),
        ("stock_minimo_alerta", "Numero", False, False, False),
        ("img_foto", "Contenedor", False, False, False)
    ], "#F57F17")

    add_table_entity("tbl_lot", "LOTES (Control FEFO)", 1750, 560, 250, [
        ("__pk_id_lote", "Texto (UUID)", True, False, False),
        ("_kf_id_articulo", "Texto", False, True, False),
        ("numero_lote", "Texto", False, False, False),
        ("fecha_vencimiento", "Fecha", False, False, False),
        ("costo_unitario", "Numero", False, False, False),
        ("stock_actual", "Numero", False, False, False),
        ("c_dias_vencimiento", "Calculo Num", False, False, True),
        ("c_estado_fefo", "Calculo Semáforo", False, False, True)
    ], "#1B5E20")

    add_table_entity("tbl_kar", "TRANSACCIONES_KARDEX", 1750, 880, 260, [
        ("__pk_id_movimiento", "Texto (UUID)", True, False, False),
        ("_kf_id_lote", "Texto", False, True, False),
        ("_kf_id_articulo", "Texto", False, True, False),
        ("_kf_id_usuario", "Texto", False, True, False),
        ("_kf_id_origen", "Texto (UUID Ref)", False, False, False),
        ("tipo_movimiento", "Texto (ENT/SAL/BAJA)", False, False, False),
        ("cantidad", "Numero (+/-)", False, False, False),
        ("fecha_hora", "Timestamp", False, False, False)
    ], "#263238")

    # CONECTORES RELACIONALES (CROW'S FOOT 1:N)
    add_fk_rel("rel_p_c", "tbl_pac", "tbl_com", "1 : N")
    add_fk_rel("rel_p_a", "tbl_pac", "tbl_adu", "1 : N")
    add_fk_rel("rel_p_adm", "tbl_pac", "tbl_adm", "1 : N")
    add_fk_rel("rel_u_adm", "tbl_usr", "tbl_adm", "1 : N")
    add_fk_rel("rel_adm_at", "tbl_adm", "tbl_ate", "1 : N")
    add_fk_rel("rel_at_rx", "tbl_ate", "tbl_rec", "1 : 1..N")
    add_fk_rel("rel_rx_drx", "tbl_rec", "tbl_drec", "1 : N")
    add_fk_rel("rel_rx_des", "tbl_rec", "tbl_des", "1 : 0..1")
    add_fk_rel("rel_des_ddes", "tbl_des", "tbl_ddes", "1 : N")
    add_fk_rel("rel_art_drx", "tbl_art", "tbl_drec", "1 : N")
    add_fk_rel("rel_art_lot", "tbl_art", "tbl_lot", "1 : N")
    add_fk_rel("rel_lot_ddes", "tbl_lot", "tbl_ddes", "1 : N")
    add_fk_rel("rel_lot_kar", "tbl_lot", "tbl_kar", "1 : N")

    # Write to file with pretty formatting
    xml_str = ET.tostring(mxfile, encoding='utf-8')
    dom = minidom.parseString(xml_str)
    pretty_xml = dom.toprettyxml(indent="  ", encoding='utf-8')
    
    with open('MER_Farmacia_Inventario_FileMaker_Oficial.drawio', 'wb') as f:
        f.write(pretty_xml)
    print("Archivo 'MER_Farmacia_Inventario_FileMaker_Oficial.drawio' generado exitosamente con 2 páginas.")

if __name__ == '__main__':
    create_drawio()
