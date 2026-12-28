# -*- coding: utf-8 -*-
import xml.etree.ElementTree as ET
from xml.dom import minidom
import math

def build_drawio_bn():
    mxfile = ET.Element('mxfile', {'host': 'Electron'})
    
    # =========================================================================
    # PÁGINA 1: MODELO ENTIDAD-RELACIÓN CONCEPTUAL (CHEN) - 100% BLANCO Y NEGRO
    # =========================================================================
    diag1 = ET.SubElement(mxfile, 'diagram', {'name': '1. MER Conceptual Completo (Chen B-N)', 'id': 'dia_chen_bn'})
    model1 = ET.SubElement(diag1, 'mxGraphModel', {
        'dx': '3600', 'dy': '2200', 'grid': '1', 'gridSize': '10', 'guides': '1',
        'tooltips': '1', 'connect': '1', 'arrows': '1', 'fold': '1', 'page': '1',
        'pageScale': '1', 'pageWidth': '4200', 'pageHeight': '2800', 'math': '0', 'shadow': '0'
    })
    root1 = ET.SubElement(model1, 'root')
    ET.SubElement(root1, 'mxCell', {'id': '0'})
    ET.SubElement(root1, 'mxCell', {'id': '1', 'parent': '0'})

    # Helpers
    def add_entity(cid, name, x, y, w=180, h=46):
        style = "rounded=0;whiteSpace=wrap;html=1;fontStyle=1;fontSize=13;align=center;verticalAlign=middle;strokeColor=#000000;fillColor=#FFFFFF;strokeWidth=2.4;fontColor=#000000;"
        c = ET.SubElement(root1, 'mxCell', {'id': cid, 'parent': '1', 'style': style, 'value': name, 'vertex': '1'})
        ET.SubElement(c, 'mxGeometry', {'x': str(x), 'y': str(y), 'width': str(w), 'height': str(h), 'as': 'geometry'})

    def add_relation(cid, name, x, y, w=130, h=46):
        style = "rhombus;whiteSpace=wrap;html=1;fontStyle=1;fontSize=11;align=center;verticalAlign=middle;strokeColor=#000000;fillColor=#FFFFFF;strokeWidth=1.8;fontColor=#000000;"
        c = ET.SubElement(root1, 'mxCell', {'id': cid, 'parent': '1', 'style': style, 'value': name, 'vertex': '1'})
        ET.SubElement(c, 'mxGeometry', {'x': str(x), 'y': str(y), 'width': str(w), 'height': str(h), 'as': 'geometry'})

    def add_attr(aid, name, x, y, is_pk=False, w=125, h=30):
        if is_pk:
            style = "ellipse;whiteSpace=wrap;html=1;fontSize=11;align=center;verticalAlign=middle;strokeColor=#000000;fillColor=#FFFFFF;strokeWidth=2.2;fontStyle=1;fontColor=#000000;"
            val = f"&lt;u&gt;{name}&lt;/u&gt;"
        else:
            style = "ellipse;whiteSpace=wrap;html=1;fontSize=10;align=center;verticalAlign=middle;strokeColor=#000000;fillColor=#FFFFFF;strokeWidth=1.2;fontColor=#000000;"
            val = name
        c = ET.SubElement(root1, 'mxCell', {'id': aid, 'parent': '1', 'style': style, 'value': val, 'vertex': '1'})
        ET.SubElement(c, 'mxGeometry', {'x': str(x), 'y': str(y), 'width': str(w), 'height': str(h), 'as': 'geometry'})

    def add_edge(eid, src, tgt, label="", stroke="#000000", width="1.6", dashed="0"):
        d_str = "dashed=1;" if dashed == "1" else ""
        style = f"endArrow=none;html=1;rounded=0;strokeColor={stroke};strokeWidth={width};fontSize=11;fontStyle=1;labelBackgroundColor=#FFFFFF;fontColor=#000000;{d_str}"
        c = ET.SubElement(root1, 'mxCell', {'id': eid, 'parent': '1', 'source': src, 'target': tgt, 'style': style, 'value': label, 'edge': '1'})
        ET.SubElement(c, 'mxGeometry', {'relative': '1', 'as': 'geometry'})

    def attach_attributes(ent_id, ent_x, ent_y, ent_w, ent_h, attr_list, layout_type="surround"):
        # Place attributes around the entity cleanly
        n = len(attr_list)
        for i, item in enumerate(attr_list):
            is_pk = False
            if isinstance(item, tuple):
                name, is_pk = item
            else:
                name = item
            
            aid = f"a_{ent_id}_{i}"
            eid = f"ea_{ent_id}_{i}"
            
            if layout_type == "top":
                # horizontal row above
                spacing = 135
                start_x = ent_x + (ent_w / 2) - ((n * spacing) / 2)
                ax = start_x + (i * spacing)
                ay = ent_y - 70
            elif layout_type == "bottom":
                # horizontal row below
                spacing = 135
                start_x = ent_x + (ent_w / 2) - ((n * spacing) / 2)
                ax = start_x + (i * spacing)
                ay = ent_y + ent_h + 40
            elif layout_type == "left":
                # vertical column left
                spacing = 38
                start_y = ent_y + (ent_h / 2) - ((n * spacing) / 2)
                ax = ent_x - 145
                ay = start_y + (i * spacing)
            elif layout_type == "right":
                # vertical column right
                spacing = 38
                start_y = ent_y + (ent_h / 2) - ((n * spacing) / 2)
                ax = ent_x + ent_w + 30
                ay = start_y + (i * spacing)
            else:
                # arc / surround
                angle = (2 * math.pi * i) / n
                dist_x = (ent_w / 2) + 80
                dist_y = (ent_h / 2) + 65
                ax = int(ent_x + (ent_w / 2) + dist_x * math.cos(angle) - 60)
                ay = int(ent_y + (ent_h / 2) + dist_y * math.sin(angle) - 15)
                
            add_attr(aid, name, int(ax), int(ay), is_pk=is_pk)
            add_edge(eid, ent_id, aid, width="1", stroke="#555555")

    # 1. ENTIDADES CONCEPTUALES PRINCIPALES (B/N)
    # Pacientes y Admisión
    add_entity("e_pac", "PACIENTES", 600, 600, 190, 48)
    attach_attributes("e_pac", 600, 600, 190, 48, [
        ("id_paciente", True), "ci_numero", "nombres", "apellidos", "fecha_nacimiento", "telefono", "direccion"
    ], layout_type="left")

    add_entity("e_com", "COMPROMISOS_ANUALES", 600, 1000, 210, 46)
    attach_attributes("e_com", 600, 1000, 210, 46, [
        ("id_compromiso", True), "gestion_anio", "fecha_firma", "firma_digital", "vigente_sn"
    ], layout_type="bottom")

    add_entity("e_adu", "ADULTOS_AUTORIZADOS", 600, 250, 200, 46)
    attach_attributes("e_adu", 600, 250, 200, 46, [
        ("id_adulto", True), "nombre_completo", "ci_numero", "parentesco", "telefono"
    ], layout_type="top")

    add_entity("e_adm", "ADMISIONES", 1050, 600, 180, 48)
    attach_attributes("e_adm", 1050, 600, 180, 48, [
        ("id_admision", True), "fecha_admision", "puntaje_social", "es_urgencia", "resultado_estrato"
    ], layout_type="top")

    add_entity("e_usr", "USUARIOS", 1250, 180, 170, 46)
    attach_attributes("e_usr", 1250, 180, 170, 46, [
        ("id_usuario", True), "cuenta", "nombre_completo", "rol", "registro_prof"
    ], layout_type="top")

    # Atención Médica y Procedimientos
    add_entity("e_ate", "ATENCIONES", 1500, 600, 180, 48)
    attach_attributes("e_ate", 1500, 600, 180, 48, [
        ("id_atencion", True), "fecha_atencion", "peso_kg", "talla_cm", "presion_art", "saturacion_spo2", "temperatura", "diagnostico", "autoriza_criterio"
    ], layout_type="bottom")

    add_entity("e_der", "DERIVACIONES", 1500, 950, 170, 44)
    attach_attributes("e_der", 1500, 950, 170, 44, [
        ("id_derivacion", True), "tipo_derivacion", "motivo", "fecha_derivacion"
    ], layout_type="bottom")

    add_entity("e_pro", "PROCEDIMIENTOS_SALA", 1950, 850, 210, 46)
    attach_attributes("e_pro", 1950, 850, 210, 46, [
        ("id_procedimiento", True), "tipo_procedimiento", "fecha_hora", "observaciones"
    ], layout_type="bottom")

    add_entity("e_con", "CONSUMOS_INSUMO", 2400, 850, 180, 44)
    attach_attributes("e_con", 2400, 850, 180, 44, [
        ("id_consumo", True), "cantidad_usada"
    ], layout_type="bottom")

    # Farmacia, Prescripción y Despacho
    add_entity("e_rec", "RECETAS", 1950, 420, 170, 46)
    attach_attributes("e_rec", 1950, 420, 170, 46, [
        ("id_receta", True), "fecha_receta", "estado_dispensacion", "indicaciones"
    ], layout_type="top")

    add_entity("e_drec", "DETALLE_RECETA", 2400, 420, 180, 44)
    attach_attributes("e_drec", 2400, 420, 180, 44, [
        ("id_det_receta", True), "dosis_indicada", "frecuencia", "cantidad_prescrita"
    ], layout_type="top")

    add_entity("e_des", "DESPACHOS_DOTACION", 1950, 200, 190, 46)
    attach_attributes("e_des", 1950, 200, 190, 46, [
        ("id_despacho", True), "fecha_hora_despacho", "valida_social"
    ], layout_type="top")

    add_entity("e_ddes", "DETALLE_DESPACHO", 2400, 200, 180, 44)
    attach_attributes("e_ddes", 2400, 200, 180, 44, [
        ("id_det_despacho", True), "cantidad_entregada", "precio_congelado"
    ], layout_type="top")

    # Artículos, Lotes y Kardex
    add_entity("e_art", "ARTICULOS_INVENTARIO", 2850, 420, 210, 48)
    attach_attributes("e_art", 2850, 420, 210, 48, [
        ("id_articulo", True), "codigo_barras", "nombre_generico", "forma_farmaceutica", "unidad_dispensacion", "stock_minimo"
    ], layout_type="right")

    add_entity("e_lot", "LOTES", 2850, 680, 180, 48)
    attach_attributes("e_lot", 2850, 680, 180, 48, [
        ("id_lote", True), "numero_lote", "fecha_vencimiento", "costo_unitario", "stock_actual", "estado_fefo"
    ], layout_type="right")

    add_entity("e_kar", "TRANSACCIONES_KARDEX", 2850, 950, 200, 46)
    attach_attributes("e_kar", 2850, 950, 200, 46, [
        ("id_movimiento", True), "tipo_movimiento", "cantidad", "fecha_hora", "saldo_lote"
    ], layout_type="right")

    add_entity("e_prov", "PROVEEDORES", 3350, 200, 170, 44)
    attach_attributes("e_prov", 3350, 200, 170, 44, [
        ("id_proveedor", True), "razon_social", "contacto", "telefono"
    ], layout_type="top")

    add_entity("e_ing", "INGRESOS_COMPRAS", 3350, 420, 180, 46)
    attach_attributes("e_ing", 3350, 420, 180, 46, [
        ("id_ingreso", True), "numero_factura", "fecha_ingreso"
    ], layout_type="bottom")

    # RELACIONES (ROMBOS B/N)
    add_relation("r_p_c", "suscribe", 645, 800, 110, 44)
    add_edge("er_pc1", "e_pac", "r_p_c", "(1,1)", width="2")
    add_edge("er_pc2", "r_p_c", "e_com", "(0,N)", width="2")

    add_relation("r_p_a", "autoriza", 645, 420, 110, 44)
    add_edge("er_pa1", "e_pac", "r_p_a", "(1,1)", width="2")
    add_edge("er_pa2", "r_p_a", "e_adu", "(0,N)", width="2")

    add_relation("r_p_adm", "solicita", 870, 602, 110, 44)
    add_edge("er_padm1", "e_pac", "r_p_adm", "(1,1)", width="2")
    add_edge("er_padm2", "r_p_adm", "e_adm", "(0,N)", width="2")

    add_relation("r_adm_ate", "habilita", 1310, 602, 110, 44)
    add_edge("er_aa1", "e_adm", "r_adm_ate", "(1,1)", width="2")
    add_edge("er_aa2", "r_adm_ate", "e_ate", "(0,N)", width="2")

    add_edge("er_u_adm", "e_usr", "e_adm", "evalua (0,N)", width="1.6")
    add_edge("er_u_ate", "e_usr", "e_ate", "atiende (0,N)", width="1.6")

    add_relation("r_ate_der", "deriva", 1535, 780, 100, 40)
    add_edge("er_ad1", "e_ate", "r_ate_der", "(1,1)", width="2")
    add_edge("er_ad2", "r_ate_der", "e_der", "(0,1)", width="2")

    add_relation("r_ate_pro", "ejecuta", 1750, 720, 110, 44)
    add_edge("er_ap1", "e_ate", "r_ate_pro", "(1,1)", width="2")
    add_edge("er_ap2", "r_ate_pro", "e_pro", "(0,N)", width="2")

    add_relation("r_pro_con", "consume", 2220, 850, 100, 42)
    add_edge("er_pcon1", "e_pro", "r_pro_con", "(1,1)", width="2")
    add_edge("er_pcon2", "r_pro_con", "e_con", "(1,N)", width="2")

    add_relation("r_ate_rec", "prescribe", 1750, 510, 110, 44)
    add_edge("er_ar1", "e_ate", "r_ate_rec", "(1,1)", width="2")
    add_edge("er_ar2", "r_ate_rec", "e_rec", "(0,1)", width="2")

    add_relation("r_rec_drec", "compuesta_por", 2200, 420, 120, 42)
    add_edge("er_rd1", "e_rec", "r_rec_drec", "(1,1)", width="2")
    add_edge("er_rd2", "r_rec_drec", "e_drec", "(1,N)", width="2")

    add_relation("r_rec_des", "valida_social", 1980, 310, 120, 42)
    add_edge("er_rdes1", "e_rec", "r_rec_des", "(1,1)", width="2")
    add_edge("er_rdes2", "r_rec_des", "e_des", "(0,1)", width="2")

    add_relation("r_des_ddes", "entrega", 2200, 200, 110, 42)
    add_edge("er_dd1", "e_des", "r_des_ddes", "(1,1)", width="2")
    add_edge("er_dd2", "r_des_ddes", "e_ddes", "(1,N)", width="2")

    add_edge("er_drec_art", "e_drec", "e_art", "indica (1,1):(0,N)", width="1.6")

    add_relation("r_art_lot", "posee_lotes", 2885, 550, 110, 44)
    add_edge("er_al1", "e_art", "r_art_lot", "(1,1)", width="2")
    add_edge("er_al2", "r_art_lot", "e_lot", "(0,N)", width="2")

    add_edge("er_lot_ddes", "e_lot", "e_ddes", "abastece_fefo (0,N)", width="2")
    add_edge("er_lot_con", "e_lot", "e_con", "descarga (0,N)", width="1.6")

    add_relation("r_lot_kar", "audita", 2895, 820, 100, 42)
    add_edge("er_lk1", "e_lot", "r_lot_kar", "(1,1)", width="2")
    add_edge("er_lk2", "r_lot_kar", "e_kar", "(0,N)", width="2")

    add_edge("er_prov_ing", "e_prov", "e_ing", "abastece (1,1):(0,N)", width="1.6")
    add_edge("er_ing_lot", "e_ing", "e_lot", "crea_lote (1,1):(1,N)", width="1.6")

    # =========================================================================
    # PÁGINA 2: MODELO RELACIONAL (TABLAS 3FN FILEMAKER) - 100% BLANCO Y NEGRO
    # =========================================================================
    diag2 = ET.SubElement(mxfile, 'diagram', {'name': '2. Modelo Relacional Tablas 3FN (B-N)', 'id': 'dia_rel_bn'})
    model2 = ET.SubElement(diag2, 'mxGraphModel', {
        'dx': '3600', 'dy': '2200', 'grid': '1', 'gridSize': '10', 'guides': '1',
        'tooltips': '1', 'connect': '1', 'arrows': '1', 'fold': '1', 'page': '1',
        'pageScale': '1', 'pageWidth': '4200', 'pageHeight': '2800', 'math': '0', 'shadow': '0'
    })
    root2 = ET.SubElement(model2, 'root')
    ET.SubElement(root2, 'mxCell', {'id': '0'})
    ET.SubElement(root2, 'mxCell', {'id': '1', 'parent': '0'})

    def add_table_bn(tid, title, x, y, w, fields):
        h = 32 + len(fields) * 24
        # Title box in clean B/N
        title_style = "swimlane;fontStyle=1;align=center;verticalAlign=top;childLayout=stackLayout;horizontal=1;startSize=30;horizontalStack=0;resizeParent=1;resizeParentMax=0;resizeLast=0;collapsible=1;marginBottom=0;html=1;fillColor=#FFFFFF;strokeColor=#000000;fontColor=#000000;fontSize=12;strokeWidth=2;"
        c = ET.SubElement(root2, 'mxCell', {'id': tid, 'parent': '1', 'style': title_style, 'value': title, 'vertex': '1'})
        ET.SubElement(c, 'mxGeometry', {'x': str(x), 'y': str(y), 'width': str(w), 'height': str(h), 'as': 'geometry'})
        
        for idx, (f_name, f_type, is_pk, is_fk, is_calc) in enumerate(fields):
            row_id = f"{tid}_r{idx}"
            bg = "#FFFFFF" if idx % 2 == 0 else "#F7F7F7"
            prefix = "[PK] " if is_pk else ("[FK] " if is_fk else ("[CALC] " if is_calc else ""))
            val_text = f"&lt;b&gt;{prefix}{f_name}&lt;/b&gt; : {f_type}"
            row_style = f"text;strokeColor=none;fillColor={bg};align=left;verticalAlign=middle;spacingLeft=8;spacingRight=6;overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;html=1;fontSize=11;fontColor=#000000;"
            r = ET.SubElement(root2, 'mxCell', {'id': row_id, 'parent': tid, 'style': row_style, 'value': val_text, 'vertex': '1'})
            ET.SubElement(r, 'mxGeometry', {'y': str(30 + idx * 24), 'width': str(w), 'height': '24', 'as': 'geometry'})

    def add_rel_bn(rel_id, src_id, tgt_id, card_label="1 : N"):
        style = "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#000000;strokeWidth=2;fontSize=11;fontStyle=1;labelBackgroundColor=#FFFFFF;fontColor=#000000;endArrow=ERmany;endFill=0;startArrow=ERone;startFill=0;"
        c = ET.SubElement(root2, 'mxCell', {'id': rel_id, 'parent': '1', 'source': src_id, 'target': tgt_id, 'style': style, 'value': card_label, 'edge': '1'})
        ET.SubElement(c, 'mxGeometry', {'relative': '1', 'as': 'geometry'})

    # Tablas B/N con todos los atributos
    add_table_bn("t_pac", "PACIENTES", 60, 420, 260, [
        ("__pk_id_paciente", "Texto (UUID)", True, False, False),
        ("ci_numero", "Texto (Unico)", False, False, False),
        ("nombres", "Texto", False, False, False),
        ("apellidos", "Texto", False, False, False),
        ("fecha_nacimiento", "Fecha", False, False, False),
        ("telefono", "Texto", False, False, False),
        ("direccion", "Texto", False, False, False),
        ("c_edad", "Calculo Num", False, False, True),
        ("c_es_menor", "Calculo Bool", False, False, True),
        ("img_foto", "Contenedor (Secure)", False, False, False)
    ])

    add_table_bn("t_com", "COMPROMISOS_ANUALES", 60, 780, 260, [
        ("__pk_id_compromiso", "Texto (UUID)", True, False, False),
        ("_kf_id_paciente", "Texto", False, True, False),
        ("gestion_anio", "Numero", False, False, False),
        ("fecha_firma", "Fecha", False, False, False),
        ("sig_firma_digital", "Contenedor (iPad)", False, False, False),
        ("c_vigente_sn", "Calculo Bool", False, False, True)
    ])

    add_table_bn("t_adu", "ADULTOS_AUTORIZADOS", 60, 120, 260, [
        ("__pk_id_adulto", "Texto (UUID)", True, False, False),
        ("_kf_id_paciente", "Texto", False, True, False),
        ("nombre_completo", "Texto", False, False, False),
        ("ci_numero", "Texto", False, False, False),
        ("parentesco", "Texto", False, False, False),
        ("telefono_contacto", "Texto", False, False, False)
    ])

    add_table_bn("t_adm", "ADMISIONES", 420, 420, 260, [
        ("__pk_id_admision", "Texto (UUID)", True, False, False),
        ("_kf_id_paciente", "Texto", False, True, False),
        ("_kf_id_usuario", "Texto", False, True, False),
        ("fecha_hora", "Timestamp", False, False, False),
        ("es_urgencia", "Numero (0/1)", False, False, False),
        ("puntaje_social", "Numero (0-26)", False, False, False),
        ("c_clasificacion", "Calculo Estrato", False, False, True)
    ])

    add_table_bn("t_usr", "USUARIOS", 420, 120, 250, [
        ("__pk_id_usuario", "Texto (UUID)", True, False, False),
        ("cuenta_usuario", "Texto", False, False, False),
        ("nombre_completo", "Texto", False, False, False),
        ("rol_sistema", "Texto", False, False, False),
        ("registro_profesional", "Texto", False, False, False)
    ])

    add_table_bn("t_ate", "ATENCIONES", 780, 420, 270, [
        ("__pk_id_atencion", "Texto (UUID)", True, False, False),
        ("_kf_id_paciente", "Texto", False, True, False),
        ("_kf_id_admision", "Texto", False, True, False),
        ("_kf_id_medico", "Texto", False, True, False),
        ("fecha_hora", "Timestamp", False, False, False),
        ("peso_kg", "Numero", False, False, False),
        ("talla_cm", "Numero", False, False, False),
        ("presion_art", "Texto", False, False, False),
        ("temperatura_c", "Numero", False, False, False),
        ("saturacion_spo2", "Numero", False, False, False),
        ("diagnostico_cie10", "Texto", False, False, False),
        ("autoriza_criterio_medico", "Numero (0/1)", False, False, False)
    ])

    add_table_bn("t_rec", "RECETAS", 1150, 260, 250, [
        ("__pk_id_receta", "Texto (UUID)", True, False, False),
        ("_kf_id_atencion", "Texto", False, True, False),
        ("_kf_id_paciente", "Texto", False, True, False),
        ("fecha_receta", "Fecha", False, False, False),
        ("estado_dispensacion", "Texto", False, False, False),
        ("observaciones", "Texto", False, False, False)
    ])

    add_table_bn("t_drec", "DETALLE_RECETA", 1490, 260, 250, [
        ("__pk_id_det_receta", "Texto (UUID)", True, False, False),
        ("_kf_id_receta", "Texto", False, True, False),
        ("_kf_id_articulo", "Texto", False, True, False),
        ("dosis_indicada", "Texto", False, False, False),
        ("frecuencia", "Texto", False, False, False),
        ("cantidad_prescrita", "Numero", False, False, False),
        ("cantidad_entregada", "Numero", False, False, False)
    ])

    add_table_bn("t_des", "DESPACHOS_DOTACION", 1150, 50, 260, [
        ("__pk_id_despacho", "Texto (UUID)", True, False, False),
        ("_kf_id_receta", "Texto", False, True, False),
        ("_kf_id_usuario_dispensa", "Texto", False, True, False),
        ("fecha_hora_despacho", "Timestamp", False, False, False),
        ("valida_social_aprobada", "Texto", False, False, False)
    ])

    add_table_bn("t_ddes", "DETALLE_DESPACHO", 1490, 50, 260, [
        ("__pk_id_det_despacho", "Texto (UUID)", True, False, False),
        ("_kf_id_despacho", "Texto", False, True, False),
        ("_kf_id_lote", "Texto", False, True, False),
        ("_kf_id_articulo", "Texto", False, True, False),
        ("cantidad_entregada", "Numero", False, False, False),
        ("precio_congelado", "Numero", False, False, False)
    ])

    add_table_bn("t_art", "ARTICULOS_INVENTARIO", 1850, 260, 260, [
        ("__pk_id_articulo", "Texto (UUID)", True, False, False),
        ("codigo_barras", "Texto", False, False, False),
        ("nombre_generico", "Texto", False, False, False),
        ("nombre_comercial", "Texto", False, False, False),
        ("forma_farmaceutica", "Texto", False, False, False),
        ("unidad_dispensacion", "Texto", False, False, False),
        ("stock_minimo_alerta", "Numero", False, False, False),
        ("img_foto", "Contenedor", False, False, False)
    ])

    add_table_bn("t_lot", "LOTES (Control FEFO)", 1850, 580, 260, [
        ("__pk_id_lote", "Texto (UUID)", True, False, False),
        ("_kf_id_articulo", "Texto", False, True, False),
        ("numero_lote", "Texto", False, False, False),
        ("fecha_vencimiento", "Fecha", False, False, False),
        ("costo_unitario", "Numero", False, False, False),
        ("stock_actual", "Numero", False, False, False),
        ("c_dias_vencimiento", "Calculo Num", False, False, True),
        ("c_estado_fefo", "Calculo Semáforo", False, False, True)
    ])

    add_table_bn("t_kar", "TRANSACCIONES_KARDEX", 1850, 900, 270, [
        ("__pk_id_movimiento", "Texto (UUID)", True, False, False),
        ("_kf_id_lote", "Texto", False, True, False),
        ("_kf_id_articulo", "Texto", False, True, False),
        ("_kf_id_usuario", "Texto", False, True, False),
        ("tipo_movimiento", "Texto (ENT/SAL/BAJA)", False, False, False),
        ("cantidad", "Numero (+/-)", False, False, False),
        ("fecha_hora", "Timestamp", False, False, False),
        ("saldo_lote", "Numero", False, False, False)
    ])

    # Conectores Relacionales B/N
    add_rel_bn("rbn_p_c", "t_pac", "t_com", "1 : N")
    add_rel_bn("rbn_p_a", "t_pac", "t_adu", "1 : N")
    add_rel_bn("rbn_p_adm", "t_pac", "t_adm", "1 : N")
    add_rel_bn("rbn_u_adm", "t_usr", "t_adm", "1 : N")
    add_rel_bn("rbn_adm_at", "t_adm", "t_ate", "1 : N")
    add_rel_bn("rbn_at_rx", "t_ate", "t_rec", "1 : 1..N")
    add_rel_bn("rbn_rx_drx", "t_rec", "t_drec", "1 : N")
    add_rel_bn("rbn_rx_des", "t_rec", "t_des", "1 : 0..1")
    add_rel_bn("rbn_des_ddes", "t_des", "t_ddes", "1 : N")
    add_rel_bn("rbn_art_drx", "t_art", "t_drec", "1 : N")
    add_rel_bn("rbn_art_lot", "t_art", "t_lot", "1 : N")
    add_rel_bn("rbn_lot_ddes", "t_lot", "t_ddes", "1 : N")
    add_rel_bn("rbn_lot_kar", "t_lot", "t_kar", "1 : N")

    # Guardar archivo
    xml_str = ET.tostring(mxfile, encoding='utf-8')
    dom = minidom.parseString(xml_str)
    pretty_xml = dom.toprettyxml(indent="  ", encoding='utf-8')
    
    with open('MER_Farmacia_Inventario_FileMaker_Oficial.drawio', 'wb') as f:
        f.write(pretty_xml)
    print("Archivo Draw.io B/N generado con éxito con todos los atributos.")

if __name__ == '__main__':
    build_drawio_bn()
