# Flores holográficas de código

**Creado por Wilson Brawny**

Un regalo digital personalizable: cuatro flores tridimensionales se forman poco a poco mediante caracteres luminosos, se balancean con el viento y reaccionan al tacto. No es un video: se dibujan en tiempo real.

| Flor | Diseño |
|---|---|
| Rosa | Pétalos rosados en capas, tallo verde |
| Tulipán | Seis pétalos en forma de copa, rosados y hojas largas |
| Lirio | Seis pétalos borgoña, estambres y motas |
| Girasol | Pétalos dorados, centro oscuro con semillas y hojas anchas |

Toca los pétalos y las hojas; arrástralos para desprenderlos. Arrastra el fondo para girar la flor y pulsa el botón circular para volver a florecer. Cada flor tiene un control para poner/quitar la etiqueta con **el nombre que tú elijas**.

## Inicio rápido

Necesitas Python 3.10 o superior y un navegador moderno.

```bash
python -m venv .venv
```

Activa el entorno: Windows PowerShell: `.\.venv\Scripts\Activate.ps1`; macOS/Linux: `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
python build.py
python -m http.server 8000 --directory dist
```

1. Introduce cualquier nombre (hasta 40 caracteres).
2. Escribe tu propia clave privada y confírmala (mínimo 12 caracteres). No se imprime ni se guarda en el código.
3. Abre http://localhost:8000 e introduce esa clave.
4. Cambia de flor usando las pestañas inferiores.

Abre el servidor local; no abras index.html con doble clic. Para visitar desde otro dispositivo usa una publicación HTTPS.

## Publicar

Construye el sitio y sube **solo dist/** a un proyecto nuevo con Netlify Drop. Comparte la URL HTTPS y, por separado, tu clave. No necesitas cuentas de Netlify para los destinatarios. No subas las plantillas ni la contraseña al sitio de producción, ni dist/ a Git.

La clave cifra el paquete mediante PBKDF2-SHA256 y AES-256-GCM; no equivale a autenticación en un servidor. Usa una frase única, larga y aleatoria y evita datos sensibles.

## Documentación

- [Guía completa, de cero a publicación](GUIA_TECNICA.md)
- [Prompt maestro reutilizable para IA](PROMPT_MAESTRO.md)
- [Pantalla de acceso y navegación](src/index.html)
- [Motores, geometría y escenas](src/scenes/)
- [Constructor y personalización](build.py)
- [Pruebas automatizadas](tests/test_build.py)

Ejecuta las pruebas:

```bash
python -m unittest discover -s tests -v
```

Verifican las cuatro escenas, el escape seguro del nombre, el cifrado y la creación de los archivos finales. Consulta la validación visual y móvil en la guía.

## Créditos

**Creado por Wilson Brawny.** Proyecto creativo desarrollado con asistencia de IA.

Tipografía Cormorant bajo SIL Open Font License 1.1: [assets/font-license.txt](assets/font-license.txt). La inclusión de la fuente no cambia su licencia. El autor puede decidir por separado la licencia del código.
