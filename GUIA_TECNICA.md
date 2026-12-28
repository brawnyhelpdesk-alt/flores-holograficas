# Guía técnica: de cero al regalo holográfico

**Creado por Wilson Brawny**

## 1. Concepto visual

El efecto combina anatomía natural, crecimiento progresivo y caracteres luminosos sobre una malla tridimensional. La silueta debe distinguirse aun sin texto. Fondo negro, tallo y hojas verdes, pétalos volumétricos, sombras, brillo localizado y etiqueta de papel marfil con cordón. Rosa intensa, tulipán rosado, lirio borgoña y girasol dorado. No es un video ni una foto con filtro.

## 2. Estructura y arquitectura

```text
flores-holograficas/
├── README.md
├── GUIA_TECNICA.md
├── PROMPT_MAESTRO.md
├── build.py
├── requirements.txt
├── src/
│   ├── index.html
│   ├── _headers
│   └── scenes/
│       ├── rose-webgl.html
│       ├── rose-canvas.html
│       ├── tulip.html
│       ├── lily.html
│       └── sunflower.html
├── assets/
│   ├── gift-type.ttf
│   └── font-license.txt
├── tests/test_build.py
└── dist/ (generado localmente; fuera de Git)
```

| Archivo | Función |
|---|---|
| src/index.html | Acceso, descifrado, pestañas, estado de nombre por flor, iframe y fallback |
| src/scenes/ | Modelos, mallas, crecimiento, color, física, selección de piezas y etiqueta |
| build.py | Inserta el nombre como literal JavaScript escapado; genera ocho variantes y cifra |
| src/_headers | Encabezados noindex, política de referencia y caché del paquete en Netlify |
| tests/test_build.py | Pruebas de integridad, parámetros, cifrado y archivos |

**Flujo:** página HTTPS → clave → Web Crypto descifra gift.bin → menú de flores → iframe srcdoc renderiza la escena → WebGL o respaldo Canvas 2D. Cada elección inicia una floración. El botón del nombre envía un mensaje gift-name a la escena sin recrearla.

## 3. Crear y personalizar

Instala Python 3.10 o superior. Abre una terminal en la raíz y activa un entorno virtual con los comandos del README. Instala requirements.txt; luego:

```bash
python build.py
python -m http.server 8000 --directory dist
```

El programa pide un nombre, una clave de 12 caracteres como mínimo y confirmación de la clave. El nombre puede incluir espacios y tildes (1 a 40 caracteres). Evita espacios al inicio o final de la clave. Usa una frase aleatoria y larga; nunca reutilices claves de cuentas.

También puedes usar `python build.py --name "Tu persona especial"` y escribir la clave cuando se solicite. Si no quieres guardar el nombre en el historial de terminal, usa el modo interactivo.

El resultado contiene index.html, gift.bin, _headers, gift-type.ttf y font-license.txt dentro de dist/. No necesitas Node, npm, Three.js, acceso a IA durante la reproducción ni un servidor de aplicaciones.

Abre http://localhost:8000. Prueba primero una clave incorrecta, luego la correcta. Tras cambiar algo, vuelve a ejecutar el constructor y recarga. Usa HTTPS en producción: Web Crypto requiere contexto seguro.

## 4. Cómo funciona la flor

### Geometría procedural

Las superficies se muestrean en coordenadas u,v para obtener posiciones 3D. Las hojas tienen línea central, perfil de anchura y curvatura; el tallo es un tubo. Los pétalos tienen profundidad, borde y ondulaciones. La forma, no el brillo, determina la especie.

En tulipán, lirio y girasol:
- curvedLeaf(a,d,width,birth,curve,...): inicio, extremo, anchura, nacimiento y curvatura de hoja.
- growTulip(), growLily(), growSunflower(): construcción de cada especie. Edita la función que se ejecuta en la plantilla correspondiente.
- mesh(...): muestreo, material, nacimiento, duración y ancla de la superficie.
- disk(...): disco central y semillas.
- flowerHalos: sombras y luminosidad ambiental localizada.

La rosa tiene dos implementaciones propias. Si modificas su anatomía, mantén la coherencia entre rose-webgl.html y rose-canvas.html. Las otras tres escenas tienen el selector FORCE_CANVAS para generar el respaldo desde el mismo archivo.

### Luz y caracteres

El fragment shader FRAG usa normales para iluminar y coordenadas UV para distribuir glifos. El atlas de caracteres se fabrica con Canvas. El efecto bloom aplica halo sin esconder el código. Canvas 2D también dispone de atlas, proyección, iluminación y gradientes.

Al recolorear una especie ajusta colors (partículas), base/bright del shader, bases/hot del Canvas, tintas del atlas, flowerHalos, gradientes CSS y color de la pestaña. En lirio, material 3 = sombras borgoña y destellos rubí. En tulipán, el mismo material es rosa. No modifiques simultáneamente todas las escenas si solo quieres alterar una.

### Tiempo, viento e interacción

birth y dur determinan cuándo aparece una superficie y su duración: tallo → hojas → capullo → pétalos → etiqueta. requestAnimationFrame mantiene el tiempo y anima ondas de viento suaves, con fuerza creciente hacia la parte superior.

hit proyecta triángulos a pantalla y selecciona la parte según profundidad. Pointer Events funcionan con ratón y táctil. Al tocar hay desplazamiento elástico; al superar el umbral de arrastre, el pétalo o la hoja desprendible recibe velocidad, cae y se desvanece. Arrastrar el fondo cambia la orientación. El botón circular reinicia la escena. Mantén cada pieza con ID y estado físico independientes.

### Etiqueta

El marcador __GIFT_LABEL_JS__ se sustituye por un literal escapado. No escribas el nombre dentro de HTML arbitrario. Canvas fillText permite dibujarlo con anchura máxima.

namePrefs en index.html define rosa activa y el resto desactivadas. Cada flor recuerda su preferencia en localStorage (flower-name-preferences). Para volver a la configuración inicial borra esa preferencia del navegador. Poner/Quitar nombre no reinicia el tiempo; si lo activas durante el crecimiento, la etiqueta espera su momento de aparición.

## 5. Publicación en Netlify

1. Crea un proyecto nuevo, o elige expresamente el que quieres actualizar. No reemplaces el regalo de otra persona.
2. Construye localmente con python build.py.
3. En un proyecto nuevo utiliza https://app.netlify.com/drop; en uno existente usa la opción de subir carpeta/ZIP en el panel. Sube únicamente dist/ con index.html en su raíz.
4. Espera a que el despliegue figure publicado.
5. Abre el enlace HTTPS en una ventana privada, prueba clave incorrecta/correcta, cambia de flor y prueba interacciones.
6. Comparte solo ese enlace y la clave por separado. Para un proyecto público con este bloqueo del regalo, el visitante no necesita una cuenta de Netlify.

Netlify puede tener límites de uso y costos según su plan; consulta el panel. El código no consume créditos de IA durante la reproducción.

## 6. Seguridad: alcance y límites

gift.bin contiene 16 bytes de salt aleatorio, 12 bytes de nonce aleatorio y el ciphertext con etiqueta de autenticación AES-GCM. El constructor y Web Crypto derivan 32 bytes mediante PBKDF2 SHA-256 con 240 000 iteraciones. Si la clave es incorrecta, el descifrado falla. Cada construcción usa salt y nonce nuevos.

Esto **no sustituye la autenticación de servidor**. Quien conozca el enlace puede descargar el paquete cifrado y probar claves fuera de línea; quien conozca la clave puede leer/copiar el contenido. No uses el regalo para datos confidenciales. noindex no garantiza privacidad. Evita incluir nombres reales, claves, dist/ o capturas privadas en Git. Usa HTTPS y una clave exclusiva. No se solicita ubicación, correo, cámara ni cuenta al destinatario.

## 7. Checklist antes de entregar

- [ ] La clave correcta abre y la incorrecta se rechaza.
- [ ] Las cuatro plantas tienen siluetas distintas y naturales.
- [ ] El crecimiento es progresivo, el viento continúa, los glifos son visibles.
- [ ] Toco cada parte y reacciona; al arrastrar un pétalo se desprende.
- [ ] Arrastrar fondo gira; reiniciar reconstruye toda la flor.
- [ ] Poner/quitar nombre no reinicia y se recuerda por flor.
- [ ] La etiqueta no tapa las flores y las cuatro pestañas caben en pantalla vertical.
- [ ] WebGL y Canvas 2D funcionales.
- [ ] Safari en iPhone físico, Chrome Android y escritorio probados.
- [ ] El repositorio no contiene claves ni nombres de regalos reales.

## 8. Diagnóstico

| Problema | Solución |
|---|---|
| No se pudo abrir | Sirve dist mediante HTTPS o localhost; verifica gift.bin y consola |
| Clave incorrecta | Usa la nueva clave exacta, prueba recargando |
| Color no cambia | Ajusta WebGL y Canvas, halo y partículas; reconstruye |
| Nombre no visible | Activa Poner nombre, espera a que termine el crecimiento |
| Nombre antiguo | Construye con otro nombre y despliega el nuevo gift.bin |
| Fluidez baja | Reduce densidad de glifos, DPR o resolución de bloom sin dañar forma ni selección |
| Blanco en iPhone | Comprueba HTTPS, Safari, WebGL y fallback Canvas; revisa errores reales |

**Creado por Wilson Brawny.**
