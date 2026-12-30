![Voxel Forge Mechanical Design](assets/banner.png)

# Voxel Forge Mechanical Design

[English](README.md) · **Español** · [Instalación](INSTALL.es.md) · [v0.1.1](CHANGELOG.md) · [Voxel Forge](https://voxelforge.org/)

Reconstruye un repuesto a partir de medidas de calibre, conserva el modelo paramétrico y compara la orientación de las capas frente a la carga.

**[Descargar Mechanical Design · v0.1.1 ZIP](https://github.com/VoxelForge3D/voxel-forge-mechanical-design/releases/download/v0.1.1/voxel-forge-mechanical-design-v0.1.1.zip)** · [Notas de versión](https://github.com/VoxelForge3D/voxel-forge-mechanical-design/releases/tag/v0.1.1) · [Todas las skills](https://github.com/VoxelForge3D/voxel-forge-3d-printing-skills/blob/main/README.es.md)

## Qué puedes crear

Una bieleta paramétrica de FreeCAD con 42 mm entre centros, taladros de 6 mm y dimensiones de 60 × 18 × 6 mm. La prueba vuelve a abrir el STEP y cambia la distancia entre centros en una copia. Genera FCStd, STEP y STL.

![Resultado del ejemplo incluido](assets/example.png)

Verifica las dimensiones ocultas, las cargas y las tolerancias con una prueba de ajuste a escala real.

## Instalación en Windows

La muestra necesita FreeCAD y un intérprete de Python capaz de importar FreeCAD. Fusion y Blender son opcionales para otros trabajos.

1. Instala [Codex](https://developers.openai.com/codex/quickstart/) o [Antigravity](https://antigravity.google/download) y [uv](https://docs.astral.sh/uv/getting-started/installation/) o Python 3.10 o superior con pip. La [guía completa](INSTALL.es.md) incluye enlaces y configuración.
2. Descomprime el ZIP de la skill fuera de las carpetas del asistente. Abre PowerShell donde está `SKILL.md`. La primera descarga de dependencias necesita conexión.
3. Elige **un** comando según el asistente que uses.

```powershell
.\install.cmd codex
.\install.cmd antigravity
.\install.cmd both
```

El instalador prepara un entorno de Python aislado para cada skill y lo comparte entre ambos asistentes. Los programas CAD y los laminadores se instalan aparte. Reinicia el asistente o abre una sesión nueva después de instalar.

## Prueba el ejemplo

```powershell
.\run.cmd doctor
.\run.cmd demo demo
.\run.cmd fit demo/link.stl --profile standard-04 --pose 0 0 0 --pose 90 0 0 --load 1 0 0 --out poses
```

Ejecuta estos comandos desde la carpeta descomprimida de la skill. Busca `Dependencies OK`. La prueba crea una carpeta nueva. Para repetirla, usa otro nombre de salida.

## Pídeselo a tu asistente

En Codex, comienza el mensaje con `$voxel-forge-mechanical-design`. En Antigravity, menciona la skill por su nombre. Adjunta los archivos de referencia.

> Replica esta bieleta a partir de las dos fotos. Los centros están a 42 mm. Usa la lectura del calibre para el espesor, conserva las cotas editables y compara dos orientaciones de impresión bajo tracción.

## Antes de imprimir

Ejecuta `.\run.cmd profiles` y adapta una copia de un perfil JSON a tu volumen de impresión, márgenes, boquilla, ancho de línea, material y holgura. Revisa la orientación frente a la carga real. Inspecciona las capas y comprueba físicamente los ajustes críticos.

El laminado automático admite perfiles locales compatibles de Anycubic Slicer Next. Se detectan OrcaSlicer, PrusaSlicer, Bambu Studio y Cura para usarlos manualmente. Fusion MCP es opcional. Las herramientas nunca envían trabajos a imprimir.

Para probar la instalación de forma aislada, ejecuta `python tests/smoke.py --demo`. El [flujo técnico en inglés](references/workflow.md) detalla comandos, métodos de medición y límites.

---

Software e instrucciones · [MIT](LICENSE) · [Identidad visual](BRAND.md) · [Voxel Forge](https://voxelforge.org/) · Santa Cruz de la Sierra, Bolivia
