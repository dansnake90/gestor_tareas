from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_aqui'  # Cambia esto en producción

# Lista temporal para almacenar tareas (en producción usarías una base de datos)
tareas = []

@app.route('/')
def index():
    """Página principal que muestra todas las tareas"""
    return render_template('index.html', tareas=tareas)

@app.route('/agregar', methods=['POST'])
def agregar_tarea():
    """Agrega una nueva tarea"""
    titulo = request.form.get('titulo')
    descripcion = request.form.get('descripcion', '')
    
    if titulo:
        nueva_tarea = {
            'id': len(tareas) + 1,
            'titulo': titulo,
            'descripcion': descripcion,
            'completada': False,
            'fecha_creacion': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        tareas.append(nueva_tarea)
        flash('Tarea agregada exitosamente', 'success')
    else:
        flash('El título de la tarea es requerido', 'error')
    
    return redirect(url_for('index'))

@app.route('/completar/<int:tarea_id>')
def completar_tarea(tarea_id):
    """Marca una tarea como completada"""
    for tarea in tareas:
        if tarea['id'] == tarea_id:
            tarea['completada'] = True
            flash('Tarea marcada como completada', 'success')
            break
    return redirect(url_for('index'))

@app.route('/eliminar/<int:tarea_id>')
def eliminar_tarea(tarea_id):
    """Elimina una tarea"""
    global tareas
    tareas = [t for t in tareas if t['id'] != tarea_id]
    flash('Tarea eliminada', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
