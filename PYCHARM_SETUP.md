# Guía: Configurar Proyecto Flask en PyCharm

## Paso 1: Abrir el Proyecto en PyCharm

1. Abre PyCharm
2. Selecciona **File → Open** (o **Archivo → Abrir**)
3. Navega a la carpeta del proyecto:
   ```
   C:\Users\Cristian\Desktop\python panxo last\flask_examen\examen
   ```
4. Haz clic en **OK** para abrir el proyecto

---

## Paso 2: Configurar el Intérprete de Python

1. Ve a **File → Settings** (o **Archivo → Configuración**)
   - En Mac/Linux: **PyCharm → Preferences**
2. En el panel izquierdo, ve a **Project: examen → Python Interpreter**
3. Si no hay intérprete configurado:
   - Haz clic en el menú desplegable junto a "Python Interpreter"
   - Selecciona **Add Interpreter → Add Local Interpreter**
   - Elige tu versión de Python (recomendado: Python 3.8 o superior)
   - Haz clic en **OK**

---

## Paso 3: Instalar las Dependencias

### Opción A: Desde la Terminal de PyCharm

1. Abre la terminal en PyCharm (parte inferior de la ventana)
2. Ejecuta:
   ```bash
   pip install -r requirements.txt
   ```

### Opción B: Desde Settings

1. Ve a **File → Settings → Project: examen → Python Interpreter**
2. Haz clic en el botón **+** (agregar paquete)
3. Busca "Flask" y haz clic en **Install Package**
4. Verifica que Flask >= 2.0 esté instalado

---

## Paso 4: Configurar la Ejecución (Run Configuration)

### Método 1: Crear Run Configuration Manualmente

1. Ve a **Run → Edit Configurations...** (o **Ejecutar → Editar Configuraciones...**)
2. Haz clic en el botón **+** (agregar nueva configuración)
3. Selecciona **Python**
4. Configura lo siguiente:
   - **Name:** `Flask App`
   - **Script path:** Selecciona `main.py` (usa el botón de carpeta)
   - **Working directory:** Debe ser la carpeta del proyecto (`examen`)
   - **Python interpreter:** Selecciona el intérprete configurado
5. Haz clic en **OK**

### Método 2: Ejecutar desde el Archivo

1. Abre el archivo `main.py`
2. Haz clic derecho en el archivo
3. Selecciona **Run 'main'** (o **Ejecutar 'main'**)
4. PyCharm creará automáticamente una configuración de ejecución

---

## Paso 5: Ejecutar la Aplicación

1. Asegúrate de que la configuración "Flask App" (o "main") esté seleccionada en la barra superior
2. Haz clic en el botón **Run** (▶️) o presiona **Shift + F10**
3. Verás en la consola:
   ```
   * Running on http://127.0.0.1:5000
   ```
4. Abre tu navegador y ve a: **http://127.0.0.1:5000**

---

## Paso 6: Verificar que Funciona

1. Deberías ver la página principal con dos botones:
   - Ejercicio 1
   - Ejercicio 2
2. Prueba hacer clic en cada botón y verificar que los formularios funcionen

---

## Solución de Problemas

### Error: "No module named 'flask'"
- **Solución:** Instala Flask desde la terminal:
  ```bash
  pip install Flask
  ```
  O verifica que el intérprete correcto esté seleccionado.

### Error: "ModuleNotFoundError"
- **Solución:** Asegúrate de que el "Working directory" en la configuración de ejecución sea la carpeta `examen`

### El servidor no inicia
- **Solución:** Verifica que el puerto 5000 no esté en uso. Puedes cambiar el puerto en `main.py`:
  ```python
  app.run(debug=True, port=5001)
  ```

### Los templates no se encuentran
- **Solución:** Verifica que la estructura de carpetas sea:
  ```
  examen/
    ├── main.py
    ├── templates/
    │   ├── index.html
    │   ├── ejercicio1.html
    │   └── ...
    └── static/
        └── styles.css
  ```

---

## Configuración Recomendada para Desarrollo

1. **Activar el modo Debug:**
   - Ya está activado en `main.py` con `debug=True`
   - Esto permite recargar automáticamente cuando cambias el código

2. **Configurar Auto-reload:**
   - En la configuración de ejecución, marca **"Auto-reload"** si está disponible

---

## Estructura Final del Proyecto en PyCharm

Tu proyecto debería verse así en PyCharm:

```
examen/
├── .idea/                    (carpeta de configuración de PyCharm)
├── __pycache__/             (archivos compilados de Python)
├── static/
│   └── styles.css
├── templates/
│   ├── ejercicio1.html
│   ├── ejercicio2.html
│   ├── index.html
│   ├── resultado1.html
│   └── resultado2.html
├── main.py
├── requirements.txt
└── TA_EX-7.docx
```

---

¡Listo! Tu proyecto debería estar funcionando correctamente en PyCharm.

