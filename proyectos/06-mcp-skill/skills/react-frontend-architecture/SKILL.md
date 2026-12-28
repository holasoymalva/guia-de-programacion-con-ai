---
name: react-frontend-architecture
description: Diseña e implementa aplicaciones React con TypeScript usando una arquitectura modular por capas core, common y features, rutas lazy, layouts compartidos y límites claros entre módulos.
---

# Arquitectura modular para frontend con React

## Objetivo

Usa esta guía cuando tengas que crear o reorganizar un frontend React con
TypeScript que deba crecer sin mezclar infraestructura, componentes genéricos y
funcionalidades del producto.

Antes de cambiar código, inspecciona el proyecto y conserva sus herramientas,
convenciones y dependencias existentes. No agregues librerías ni reemplaces la
arquitectura actual sin necesidad.

## Preservar y reutilizar el código existente

- No reescribas archivos completos ni reemplaces una arquitectura existente solo
  para ajustarla a esta guía. Integra los cambios en el diseño que ya tiene el
  proyecto, salvo que el usuario solicite una migración.
- Haz cambios pequeños y localizados que resuelvan el requerimiento. Conserva
  comportamiento, nombres públicos, contratos y estilos existentes que no estén
  dentro del alcance.
- Antes de crear un componente, hook, utilidad, cliente API o tipo, busca si el
  proyecto ya tiene uno equivalente. Reutilízalo si satisface el caso sin
  acoplar dominios que deberían permanecer separados.
- Sigue los patrones del repositorio para formularios, estado, errores, estilos,
  peticiones, pruebas y nombres. No introduzcas un patrón paralelo por
  preferencia personal.
- No dupliques lógica para evitar una refactorización pequeña y segura. Si la
  lógica existente puede extenderse sin romper consumidores, amplíala.
- No conviertas una abstracción de una sola feature en un componente global.
  Promueve código a `common/` cuando haya consumidores reales y la abstracción
  tenga una responsabilidad estable.
- No elimines código, pruebas, comentarios útiles, archivos o cambios del usuario
  que parezcan sobrantes sin comprobar primero su uso y su alcance.
- No hagas una migración masiva ni cambies contratos públicos como parte
  incidental de una funcionalidad. Si la migración es necesaria, divide el
  trabajo en pasos compatibles y explícitos.
- Si no puedes determinar si un componente o contrato se puede cambiar sin
  romper consumidores, inspecciona sus referencias y pruebas antes de editarlo.

## Estructura base

Organiza el código dentro de `src/` por responsabilidad:

```text
src/
├── app/
│   ├── providers/
│   ├── styles/
│   └── App.tsx
├── core/
│   ├── api/
│   │   ├── client.ts
│   │   ├── endpoints.ts
│   │   └── types.ts
│   ├── lazy/
│   │   └── lazyWithPreload.ts
│   └── routes/
│       ├── AppRouter.tsx
│       ├── ProtectedRoute.tsx
│       └── routePaths.ts
├── common/
│   ├── hooks/
│   ├── types/
│   ├── utils/
│   └── ui/
│       ├── layout/
│       ├── skeleton/
│       └── feedback/
├── features/
│   ├── home/
│   │   ├── api/
│   │   ├── components/
│   │   ├── context/
│   │   ├── hooks/
│   │   ├── types/
│   │   ├── utils/
│   │   ├── HomeView.tsx
│   │   └── index.ts
│   └── dashboard/
│       ├── api/
│       ├── components/
│       ├── context/
│       ├── hooks/
│       ├── types/
│       ├── utils/
│       ├── DashboardView.tsx
│       └── index.ts
└── main.tsx
```

Las carpetas `context/`, `api/`, `utils/` y `types/` dentro de una feature son
opcionales: créalas cuando haya código que las justifique. Para proyectos
pequeños, evita carpetas vacías y archivos que solo reexportan sin aportar
encapsulación.

## Responsabilidades

### `core/`

- `api/`: cliente HTTP compartido, configuración común, interceptores y tipos
  verdaderamente globales. Las llamadas propias de una funcionalidad van en
  `features/<feature>/api/`.
- `routes/`: definición y composición de rutas, guards y nombres centralizados
  de rutas.
- `lazy/`: utilidades para carga diferida y precarga. Mantén el uso de
  `React.lazy` cerca del enrutamiento.
- No importes componentes internos de features desde servicios globales de
  `core`.

### `common/`

- Guarda componentes reutilizables sin conocimiento de una feature concreta:
  botones, campos, avisos, layouts y estados visuales.
- `ui/layout/`: estructura general de la aplicación, como navegación, header,
  sidebar y contenedor de página.
- `ui/skeleton/`: placeholders reutilizables para estados de carga. Usa el
  nombre `skeleton`, no `squeleton`.
- `utils/`, `hooks/` y `types/`: solo código compartido por más de una feature.
- No importes módulos desde `features/`.

### `features/`

- Cada carpeta representa una capacidad del producto y contiene su vista,
  componentes, hooks, tipos, contexto y acceso a datos propios.
- `HomeView.tsx` y `DashboardView.tsx` componen la pantalla; delega secciones
  complejas en `components/`.
- Mantén el estado local dentro del componente cuando sea posible. Usa
  `context/` solo cuando varios componentes de la misma feature necesiten
  compartir estado.
- Expón desde `index.ts` únicamente la API pública necesaria para otras capas.
- Una feature no debe importar archivos internos de otra feature. Si ambas
  necesitan una pieza genérica, muévela a `common/`; si es una integración
  transversal, evalúa `core/`.

### `app/`

- Compón proveedores globales, estilos base y el componente raíz.
- Mantén aquí solo inicialización global; no conviertas `app/` en un depósito de
  lógica de negocio.

## Reglas de dependencias

1. `common/` no depende de `core/` ni de `features/`.
2. `features/` puede usar `common/` y servicios públicos de `core/`.
3. `core/` no depende de implementaciones internas de `features/`.
4. `app/` y `core/routes/` conectan las vistas públicas de las features.
5. Evita dependencias circulares y accesos profundos como
   `features/home/components/internal/...`.
6. Usa imports absolutos o relativos según la configuración existente; no
   introduzcas alias de rutas sin configurar también TypeScript y el bundler.

## Rutas y carga diferida

- Carga las vistas de página con `React.lazy` y `Suspense` para dividir el
  bundle por ruta.
- Coloca fallbacks de carga adecuados usando los skeletons de `common/ui`.
- Mantén guards de autenticación/autorización en la capa de rutas, no dentro de
  cada vista.
- Añade una ruta de página no encontrada y conserva una navegación accesible.
- No uses lazy loading para componentes minúsculos sin beneficio medible.

## Componentes y tipos

- Usa nombres PascalCase para componentes y archivos de componentes:
  `DashboardView.tsx`, `MetricCard.tsx`.
- Usa camelCase para hooks y utilidades: `useDashboard.ts`,
  `formatCurrency.ts`.
- Usa `types/` en plural y define tipos cerca de la feature que los utiliza.
- Evita `any`; modela estados de carga, error y datos con tipos explícitos.
- Mantén componentes pequeños, accesibles y enfocados en una responsabilidad.
- Separa presentación y acceso a datos cuando eso mejore la claridad; no crees
  capas mecánicas para cada componente.

## Hooks personalizados: tipado estricto

- Todo hook personalizado debe tener un contrato TypeScript explícito: tipa sus
  parámetros y su tipo de retorno. No dejes que `any` o inferencias accidentales
  formen parte de su API.
- Usa genéricos con restricciones cuando el hook deba preservar una relación
  entre entrada y salida. Evita genéricos que no aporten seguridad ni
  reutilización real.
- Modela estados asíncronos con uniones discriminadas (`idle`, `loading`,
  `success`, `error`) para que TypeScript pueda estrechar el tipo según el
  estado.
- Tipar explícitamente valores de `useState`, `useReducer`, `useRef`,
  `useContext`, eventos y funciones de retorno cuando la inferencia no exprese
  claramente el contrato.
- Define acciones de reducers como uniones discriminadas y valida los datos
  externos en el límite de la aplicación. TypeScript no valida respuestas HTTP
  durante la ejecución.
- Usa `unknown` para datos externos no confiables y estrecha el tipo con
  validaciones o type guards. No ocultes errores de tipos con `any` ni casts
  inseguros.
- Mantén estable y pequeño el tipo de retorno público del hook. No expongas
  detalles internos de implementación si el consumidor no los necesita.
- Sigue las reglas de React Hooks: llama hooks en el nivel superior y nunca de
  forma condicional. Incluye dependencias correctas en efectos y callbacks para
  evitar valores obsoletos.
- Añade pruebas que comprueben los estados y comportamientos relevantes del
  hook; aprovecha el chequeo TypeScript existente para validar sus contratos.

## Rendimiento avanzado

- Mide antes de optimizar. Usa React DevTools Profiler o las herramientas de
  rendimiento del navegador para localizar renders costosos y comprueba la
  mejora después del cambio.
- Mantén el estado lo más cerca posible de sus consumidores. Evita poner estado
  local de una pantalla en un provider global, ya que puede propagar renders a
  toda la aplicación.
- Divide contextos grandes por responsabilidad o frecuencia de actualización.
  Usa selectores de estado solo si el proyecto ya tiene una solución adecuada o
  existe un problema medido que lo justifique.
- Aplica `React.memo` a componentes costosos con props estables; usa
  `useMemo` para cálculos realmente costosos y `useCallback` cuando la identidad
  estable de una función evite trabajo en consumidores memoizados o efectos.
  No los añadas de forma automática a cada componente o función.
- Para actualizaciones visuales costosas no urgentes, considera
  `useDeferredValue` o `useTransition`. Para búsquedas, usa debounce cuando
  reduzca trabajo o peticiones y cancela solicitudes obsoletas si el cliente lo
  permite.
- Virtualiza listas grandes y considera paginación o carga incremental. Reutiliza
  las dependencias ya presentes antes de proponer otra librería.
- Divide el bundle por rutas con carga diferida; precarga módulos solo cuando
  haya una señal de navegación probable y el costo sea aceptable.
- Evita cálculos pesados, transformación repetida de datos y creación de objetos
  de configuración durante cada render cuando el profiler demuestre impacto.
- Conserva claves estables en listas. No uses índices como `key` si los
  elementos pueden reordenarse, insertarse o eliminarse.
- No sacrifiques legibilidad ni corrección por una optimización especulativa.
  Registra la medición o el problema observado que motivó cada optimización
  relevante.

## Proceso de implementación

1. Revisa el árbol de archivos, rutas, scripts, dependencias y patrones de UI
   existentes.
2. Crea solo las carpetas necesarias para las features solicitadas.
3. Implementa las vistas de feature y conéctalas mediante rutas lazy.
4. Reutiliza el layout y los componentes comunes; añade skeletons para cargas
   perceptibles.
5. Mantén el manejo de errores y los estados vacíos explícitos.
6. Añade o ajusta pruebas para las rutas, hooks o comportamientos nuevos.
7. Ejecuta las comprobaciones disponibles del proyecto, como lint, pruebas y
   build, e informa cualquier validación que no se haya podido ejecutar.

## Reglas para repositorios grandes

- Empieza identificando la raíz del repositorio, los workspaces o aplicaciones,
  el paquete afectado, sus rutas de entrada, scripts y convenciones. No asumas
  que todo el repositorio es una sola aplicación React.
- Limita la exploración al flujo y a los módulos relacionados con la solicitud.
  Usa búsquedas de símbolos, importaciones y referencias para seguir el impacto
  antes de abrir o cambiar áreas no relacionadas.
- Antes de modificar `core/`, `common/`, proveedores globales o configuración
  compartida, identifica sus consumidores y contratos. Un cambio compartido
  puede afectar varias features o aplicaciones.
- Mantén los límites de paquetes y workspaces. Reutiliza una dependencia
  compartida existente en vez de agregar otra; no muevas código entre paquetes
  sin una necesidad clara.
- Implementa por cortes verticales pequeños: por ejemplo, una ruta y su feature
  primero; valida ese corte antes de extender el patrón a más pantallas.
- Evita renombrados y movimientos masivos en una tarea funcional. Si son
  imprescindibles, actualiza todos los imports, exports, rutas, pruebas y
  configuración afectada de forma coordinada.
- Considera compatibilidad hacia atrás para rutas, datos persistidos, eventos,
  API y componentes compartidos. No cambies su forma o semántica sin revisar
  consumidores y pruebas.
- Ejecuta primero lint, pruebas y build del paquete afectado. Amplía la
  validación a otros paquetes cuando el cambio toque interfaces compartidas o
  la validación focalizada revele impacto adicional.
- No agregues archivos, carpetas, capas o documentación para escenarios
  hipotéticos. Mantén cada cambio vinculado al requerimiento y reporta las áreas
  que deliberadamente quedaron fuera de alcance.

## Criterio para compartir código

No muevas algo a `common/` solo para evitar duplicación hipotética. Compártelo
cuando tenga más de un consumidor real y una interfaz estable. Mantén los
detalles de `home` y `dashboard` dentro de sus features hasta que exista una
necesidad concreta de reutilización.
