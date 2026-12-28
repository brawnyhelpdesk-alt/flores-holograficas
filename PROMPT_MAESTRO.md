# Prompt maestro: flores holográficas interactivas

**Creado por Wilson Brawny**

Copia desde «Actúa» hasta «Criterios de aceptación» en un asistente de programación. Úsalo para crear otra experiencia desde cero o para modificar este repositorio. Los parámetros los elige quien crea el regalo.

---

Actúa como desarrollador frontend senior, artista técnico de gráficos 3D y diseñador de experiencias móviles. Construye una web original de flores holográficas que se forme frente al usuario. Acredita el proyecto en el README como **«Creado por Wilson Brawny»**. Genera geometría, caracteres y elementos originales; no copies recursos de terceros.

## Requisitos

1. **Personalización.** El nombre debe ser configurable mediante una entrada para quien construye la página. La contraseña se define en terminal mediante entrada privada, no en el código ni en Git. La persona destinataria solo necesita enlace HTTPS y clave, sin cuentas ni apps.
2. **Cuatro flores.** Rosa de pétalos rosados superpuestos, tulipán rosa en forma de copa, lirio borgoña/vino tinto con seis pétalos grandes y estambres, girasol dorado con disco oscuro de semillas. Cada especie tendrá anatomía reconocible, tallo verde y hojas distintas. No uses una misma silueta recoloreada.
3. **Holograma.** Fondo negro, miles de letras, números y símbolos pequeños visibles sobre la superficie 3D. Brillo localizado y sombras de volumen. No uses fotos con filtros, videos, emojis o pétalos planos genéricos. No ocultes el código con el halo.
4. **Crecimiento.** Comenzar casi en negro; formar tallo, hojas, capullo, pétalos y etiqueta. Anima el despliegue con tiempos por pieza. Una vez completa, la flor sigue viva: viento ligero, partículas y destellos suaves.
5. **Tacto.** Cada pétalo y hoja tiene ID y estado físico. Tocar genera reacción elástica, un arrastre suficiente desprende el elemento, que cae y se desvanece. Arrastrar el fondo gira la planta. Incluye botón volver a florecer.
6. **Etiqueta personalizable.** Papel marfil, tipografía cursiva y cordón en el tallo con únicamente el nombre elegido. Todas las flores tienen control Poner nombre / Quitar nombre individual, sin reiniciar la escena. Recuerda la elección por flor. Rosa activa inicialmente, demás desactivadas.
7. **Interfaz.** Cuatro pestañas abajo. Pantalla vertical touch-first, zonas seguras de iPhone, nada que tape la flor. Sin logos de herramientas, textos decorativos ni controles sin función.
8. **Motor.** HTML/CSS/JS, WebGL con geometría paramétrica, shaders y atlas de glifos; Canvas 2D de respaldo funcional. Pointer Events y requestAnimationFrame. Limita DPR y densidad cuando haga falta. Sin llamadas a un modelo de IA en ejecución.
9. **Acceso.** En un regalo estático, construye un paquete con AES-256-GCM, salt y nonce aleatorios y PBKDF2-SHA256 de 240 000 iteraciones. Descifra con Web Crypto tras introducir la clave. No almacenes las claves reales ni nombres reales en Git. Documenta los límites de cifrado del cliente y contraseñas débiles; no lo confundas con autenticación de servidor.
10. **Entrega.** Organiza el código en archivos editables, constructor, dependencia, documentación, pruebas y dist generada fuera de Git. Explica cómo probar en localhost y publicar en un proyecto nuevo de Netlify. No alteres otros proyectos existentes.

## Flujo de trabajo

- Analiza formas y proporciones de cada flor; diseña primero la malla y luego iluminación.
- Implementa una especie por vez; verifica la silueta completamente abierta.
- Mantén coherencia entre WebGL y Canvas, incluyendo colores de shader, gradientes, partículas, halo y pestañas.
- No des por finalizada una flor plana, apagada, deformada o tapada por la etiqueta.
- Verifica visualmente móvil vertical y escritorio. Prueba una clave incorrecta y correcta, arrastre de pétalos y botón de nombre.
- No inventes pruebas ni rendimiento. Si no tienes iPhone físico, reconoce que Safari iOS real sigue pendiente.
- Incluye README con «Creado por Wilson Brawny», GUIA_TECNICA.md, PROMPT_MAESTRO.md, .gitignore y pruebas.
- Si es un cambio a un portal existente, modifica solo lo solicitado, conserva otros proyectos y controla la URL de despliegue.

## Criterios de aceptación

Regalo reproducible sin nombre o contraseña fija; cuatro plantas distintas que crecen y se mueven, pétalos individualmente interactivos, etiqueta configurable por flor y visual adaptada al móvil. Entrega comandos exactos, pruebas ejecutadas y limitaciones reales.

---

## Prompts breves para cambios futuros

- **Color:** «Cambia solo [flor] a [color], conservando anatomía, tiempo y física; actualiza shader, Canvas, halo, partículas y pestaña. No cambies las demás».
- **Nombre:** «Genera una copia con el nombre que te indique. Pide clave mediante entrada privada. No publiques la clave ni el nombre en Git».
- **Forma:** «Revisa la silueta de [especie] con anatomía natural. Corrige número, curvatura y profundidad de pétalos, estambres, tallo y hojas en WebGL y Canvas sin eliminar caracteres».
- **Rendimiento:** «Mide la fluidez en móvil y reduce densidad, DPR o bloom sin perder selección de pétalos. Documenta datos medidos, no inventes FPS».
- **Publicación:** «Construye dist, súbela a un proyecto independiente, comprueba las claves correcta/incorrecta y dame la URL. No modifiques el portal original».

**Creado por Wilson Brawny.**
