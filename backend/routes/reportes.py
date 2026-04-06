import os
from flask import Blueprint, jsonify, send_file, request
from flask_jwt_extended import jwt_required
from models.reporte import Reporte
from models.models_admin import db, Proveedor, Veterinario, Avicultor
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from sqlalchemy import text

reportes_bp = Blueprint('reportes', __name__)

def verificar_estructura_db():
    try:
        db.session.execute(text("SELECT archivo FROM reportes LIMIT 1"))
    except Exception:
        db.session.rollback()
        try:
            db.session.execute(text("ALTER TABLE reportes ADD COLUMN archivo VARCHAR(255)"))
            db.session.commit()
        except:
            db.session.rollback()

BASE_REPORTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'reportes')

@reportes_bp.route('/reportes', methods=['GET'])
@jwt_required()
def obtener_reportes():
    verificar_estructura_db()
    try:
        fecha_inicio = request.args.get('fecha_inicio')
        fecha_fin = request.args.get('fecha_fin')
        
        query = Reporte.query
        
        if fecha_inicio:
            try:
                inicio = datetime.strptime(fecha_inicio, '%Y-%m-%d')
                query = query.filter(Reporte.fecha >= inicio)
            except ValueError:
                return jsonify({"error": "Formato de fecha_inicio inválido. Debe ser YYYY-MM-DD"}), 400
                
        if fecha_fin:
            try:
                fin_str = f"{fecha_fin} 23:59:59"
                fin = datetime.strptime(fin_str, '%Y-%m-%d %H:%M:%S')
                query = query.filter(Reporte.fecha <= fin)
            except ValueError:
                return jsonify({"error": "Formato de fecha_fin inválido. Debe ser YYYY-MM-DD"}), 400

        reportes = query.order_by(Reporte.fecha.desc()).all()
        return jsonify([reporte.to_dict() for reporte in reportes]), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@reportes_bp.route('/reportes/<int:id>/descargar', methods=['GET'])
@jwt_required()
def descargar_reporte(id):
    verificar_estructura_db()
    try:
        reporte = Reporte.query.get(id)
        if not reporte:
            return jsonify({"error": "Reporte no encontrado"}), 404
        
        if not reporte.archivo or not os.path.exists(reporte.archivo):
            return jsonify({"error": "El archivo físico del reporte no existe"}), 404
            
        return send_file(reporte.archivo, as_attachment=True)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@reportes_bp.route('/reportes/<int:id>', methods=['DELETE'])
@jwt_required()
def eliminar_reporte(id):
    try:
        reporte = Reporte.query.get(id)
        if not reporte:
            return jsonify({"error": "Reporte no encontrado"}), 404
            
        if reporte.archivo and os.path.exists(reporte.archivo):
            try:
                os.remove(reporte.archivo)
            except Exception as e:
                print(f"No se pudo eliminar el archivo físico: {e}")
                
        db.session.delete(reporte)
        db.session.commit()
        
        return jsonify({"message": "Reporte eliminado correctamente"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@reportes_bp.route('/reportes', methods=['POST'])
@jwt_required()
def crear_reporte():
    verificar_estructura_db()
    try:
        ahora = datetime.now()
        anio = ahora.strftime('%Y')
        mes = ahora.strftime('%m')
        
        nombre_str = ahora.strftime('%Y%m%d_%H%M%S')
        nombre_reporte = f"Reporte_{nombre_str}"
        nombre_archivo = f"{nombre_reporte}.pdf"
        
        ruta_carpeta = os.path.join(BASE_REPORTS_DIR, anio, mes)
        if not os.path.exists(ruta_carpeta):
            os.makedirs(ruta_carpeta)
            
        ruta_archivo = os.path.join(ruta_carpeta, nombre_archivo)
        
        proveedores = Proveedor.query.all()
        veterinarios = Veterinario.query.all()
        avicultores = Avicultor.query.all()
        
        c = canvas.Canvas(ruta_archivo, pagesize=letter)
        ancho, alto = letter
        
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, alto - 50, "Reporte del Sistema HENGEST")
        
        c.setFont("Helvetica", 12)
        c.drawString(50, alto - 80, f"Fecha de generación: {ahora.strftime('%Y-%m-%d %H:%M:%S')}")
        c.drawString(50, alto - 100, f"Total proveedores: {len(proveedores)}")
        c.drawString(50, alto - 120, f"Total veterinarios: {len(veterinarios)}")
        c.drawString(50, alto - 140, f"Total avicultores: {len(avicultores)}")
        
        y = alto - 180
        
        c.setFont("Helvetica-Bold", 12)
        c.drawString(50, y, "Lista de proveedores:")
        y -= 20
        c.setFont("Helvetica", 10)
        for p in proveedores:
            c.drawString(70, y, f"- {p.nombre} (Contacto: {p.contacto})")
            y -= 15
            if y < 50:
                c.showPage()
                y = alto - 50
        
        y -= 10
        c.setFont("Helvetica-Bold", 12)
        c.drawString(50, y, "Lista de veterinarios:")
        y -= 20
        c.setFont("Helvetica", 10)
        for v in veterinarios:
            esp = getattr(v, 'especialidad', 'N/A')
            c.drawString(70, y, f"- {v.nombre} (Especialidad: {esp})")
            y -= 15
            if y < 50:
                c.showPage()
                y = alto - 50
                
        y -= 10
        c.setFont("Helvetica-Bold", 12)
        c.drawString(50, y, "Lista de avicultores:")
        y -= 20
        c.setFont("Helvetica", 10)
        for a in avicultores:
            ub = getattr(a, 'lote_asignado', 'N/A')
            c.drawString(70, y, f"- {a.nombre} (Ubicación/Lote: {ub})")
            y -= 15
            if y < 50:
                c.showPage()
                y = alto - 50

        c.save()

        nuevo_reporte = Reporte(
            nombre=nombre_reporte,
            fecha=ahora,
            archivo=ruta_archivo
        )
        db.session.add(nuevo_reporte)
        db.session.commit()
        
        return jsonify({
            "message": "Reporte generado correctamente", 
            "reporte": nuevo_reporte.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
