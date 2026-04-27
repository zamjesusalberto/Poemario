# Libro de Estilo y Reglas de Digitalización - Poemario Digital

Este documento define las directrices fundamentales para la digitalización, edición y diseño del poemario. Estas reglas deben ser seguidas por cualquier asistente de IA o editor humano para asegurar la consistencia y calidad del proyecto.

## 1. Integridad del Contenido (Regla de Oro)

- **Fidelidad al Manuscrito:** Todo el contenido transcrito debe conservarse íntegramente. No se permite resumir, omitir o reducir el texto bajo ninguna circunstancia.
- **Respeto a la Obra:** El autor desea que cada palabra escrita a mano esté presente en la versión digital.
- **Mejora Ortográfica:** Se permite y recomienda la corrección de errores ortográficos, de acentuación y puntuación, siempre que no alteren el sentido original de los versos o la intención del autor.

## 2. Arquitectura de Archivos y Datos

- **Separación de Contenido y Estructura:** El texto del libro no debe residir directamente en `index.html`. El contenido se almacenará en archivos de datos (`.json` o `.md`) y se cargará dinámicamente.
- **Fuentes Originales:** La carpeta `contenido_fuente_original_manuscrita` contiene los PDFs originales. Cada transcripción debe estar vinculada a su página correspondiente del PDF si es posible (referencia visual).

## 3. Diseño Digital y Experiencia de Usuario (UX/UI)

- **Estética Premium y Rigor Editorial:** El diseño debe evocar sofisticación y modernidad, pero con la formalidad de un libro impreso de alta gama.
- **Componentes de Diseño:**
  - **Justificación de Texto:** Todo el cuerpo del texto debe estar justificado (`text-align: justify`) para mantener bloques de lectura limpios.
  - **Sangría (Indentation):** Los párrafos deben iniciar con una sangría de primera línea (mínimo 1.5rem), excepto el primer párrafo de una sección que use *Drop Cap*.
  - **Guionado (Hyphenation):** Se debe activar la división silábica automática para evitar huecos en la justificación.
  - **Tipografía:** Uso de fuentes con serifa para el cuerpo del texto (`Crimson Text`, `Playfair Display`) para dar sensación de libro físico, y sin serifa para interfaces.
  - **Efectos:** Implementar Glassmorphism (fondos semi-transparentes con desenfoque) y gradientes suaves.
  - **Animaciones:** Transiciones fluidas entre páginas, micro-interacciones en botones y efectos de entrada suaves (fade-in) para el contenido.
- **Responsividad:** El diseño debe ser "Mobile-First", garantizando una experiencia de lectura excepcional en dispositivos móviles (ajuste de márgenes, tamaño de fuente legible).
- **Versión PDF:** Se debe mantener una vista dedicada para impresión que emule una página A4 profesional, con numeración dinámica y saltos de página controlados.

## 4. Instrucciones para Asistentes de IA

- **Memoria de Contexto:** Al procesar nuevas transcripciones, siempre referenciar este archivo para asegurar que no se aplican resúmenes.
- **Formato de Salida:** La IA debe entregar el contenido en el formato estructurado definido (ej. JSON) listo para ser integrado en el motor de renderizado.

## 5. Normas de Citación y Referencias (Basado en APA 7ª Edición)

Para otorgar un carácter profesional y académico a las referencias externas mencionadas por el autor, se aplicarán los siguientes estándares de la American Psychological Association (APA 7):

- **Citas en el Texto:** Cuando se mencione una idea de otro autor, se incluirá el apellido y el año si está disponible. Ej: (Puig, 2011).
- **Citas en Bloque:** Para fragmentos de más de 40 palabras (como la "Estampa de Guerrero"), se usará un sangrado izquierdo, sin comillas, y en una fuente ligeramente distinta o tamaño menor.
- **Lista de Referencias:** Al final de cada sección o en una sección final dedicada, se listarán las fuentes citadas con el formato:
    - *Apellido, Inicial. (Año). Título del libro en cursiva. Editorial.*
- **Notas al Pie:** Se usarán para aclaraciones que no formen parte del discurso principal pero que aporten valor histórico o bibliográfico.

## 6. Glosario de Estilos Visuales (Tokens)

- **Color Primario:** (Definir según evolución del diseño)
- **Color de Fondo:** (Definir según evolución del diseño - Ej: Dark Mode Premium)
- **Espaciado:** Mantener márgenes generosos para facilitar la lectura.
