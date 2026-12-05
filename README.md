# CEREBRO

Bóveda de memoria compartida y respaldo completo de configuración para **Antigravity** y **Codex**.

## Estructura

- Raíz (`Politica.md`, `Decisiones.md`, `Pendientes.md`, `Herramientas.md`, `Proyectos/`, `memoria.py`, `gestionar.py`, `evaluar.py`, `catalogo.sqlite`): memoria operativa y scripts de Cerebro.
- `config/antigravity/`: plugins globales (`caveman`, `cerebro`, `cocoindex-code`, `grill-me`, `ponytail`, `rtk`) y skills standalone (`editorial-upv`).
- `config/codex/`: `AGENTS.md`, `hooks.json`, `RTK.md` y todas las skills globales (`skills/`).

---

## Prompt maestro (copiar y pegar en Antigravity o Codex)

```markdown
Configura, instala y toma el control completo de mi entorno (**Cerebro + Antigravity + Codex + Skills + Hooks + Reglas**) usando este repositorio:

- Repositorio: `https://github.com/C0RNEJ0/CEREBRO` (SSH: `git@github.com:C0RNEJ0/CEREBRO.git`)

Ejecuta todo en orden y adapta todas las rutas al usuario y sistema operativo actual (no dejes rutas hardcodeadas de otra máquina):

### 1. Clonar y controlar el repositorio
1. Clona el repo en `~/Documents/Codex/Cerebro` (o haz `git pull --rebase` si ya existe).
2. Lee `Politica.md` y `Herramientas.md` antes de operar sobre la memoria.
3. Nunca subas secretos, tokens, `auth.json` ni archivos temporales.
4. Al hacer commits en este o cualquier proyecto: revisa `git diff` e historial, agrupa cambios lógicos, redacta mensajes claros (`tipo(alcance): resumen` + lista breve si aplica) y usa **solo mi autoría Git** (prohibido `Co-Authored-By` de IA/agentes y lenguaje de tercero).

### 2. Instalar dependencias base
1. **Python 3.12+** (para `gestionar.py` y `sync.py`).
2. **uv + CocoIndex Code (`ccc`)**: instala con `uv tool install "cocoindex-code[full]"` y verifica `ccc --version` y que el Python de `cocoindex-code` tenga `sentence-transformers` con el modelo local `paraphrase-multilingual-MiniLM-L12-v2` (para `memoria.py search` y `evaluar.py` con `local_files_only=True`).
3. **RTK (`rtk`)**: instala `rtk` en `~/.local/bin/` y agrégalo al `PATH`. Verifica `rtk --version`.

### 3. Instalar configuración de Antigravity (`~/.gemini/`)
1. Copia `config/antigravity/GEMINI.md` a `~/.gemini/GEMINI.md` (reglas globales del espacio de trabajo).
2. Copia `config/antigravity/plugins/*` a `~/.gemini/config/plugins/` (`caveman`, `cerebro`, `cocoindex-code`, `grill-me`, `ponytail`, `rtk`).
3. Copia `config/antigravity/skills/*` a `~/.gemini/config/skills/` (`editorial-upv`).
4. Actualiza las rutas de usuario/Python/RTK/Cerebro en:
   - `~/.gemini/config/plugins/cerebro/hooks.json`
   - `~/.gemini/config/plugins/cerebro/sync.py`
   - `~/.gemini/config/plugins/cerebro/rules/AGENTS.md`
   - `~/.gemini/config/plugins/cerebro/skills/cerebro/SKILL.md`
   - `~/.gemini/config/plugins/rtk/hooks.json`

### 4. Instalar configuración de Codex (`~/.codex/`)
1. Copia `config/codex/AGENTS.md`, `config/codex/hooks.json` y `config/codex/RTK.md` a `~/.codex/`.
2. Copia `config/codex/skills/*` a `~/.codex/skills/`.
3. Actualiza las rutas de usuario/RTK/Cerebro en `~/.codex/AGENTS.md`, `~/.codex/hooks.json` y `~/.codex/skills/cerebro/SKILL.md`.

### 5. Operación permanente
Aplica estas reglas en todos los chats sin que tenga que repetirlas:
- **Caveman**: español directo, conciso, cero relleno, manteniendo precisión técnica.
- **Ponytail**: solución más simple (YAGNI), cambios mínimos y limpios.
- **Grill-Me**: al iniciar proyectos o definir planes/diseños, cuestionar y dar opciones recomendadas antes de codificar.
- **Cerebro**: seguir `Politica.md` (`gestionar.py retomar / ficha / decision`, `memoria.py search`, `catalogo.sqlite` como catálogo operativo, `Decisiones.md` para verdades confirmadas, `Pendientes.md` para inferencias, `memoria.redact` siempre, sin cargar `Chats/` ni historiales completos por defecto).
- **Respaldo**: cuando te pida sincronizar o respaldar cambios de Cerebro/skills/reglas, actualiza `config/` si hubo cambios en Antigravity/Codex y haz commit + push limpio a `C0RNEJ0/CEREBRO`.

### 6. Verificación final
Ejecuta y repórtame en tabla breve (OK / FALLO + causa):
1. `rtk --version` y `ccc --version`
2. `python gestionar.py retomar "Cerebro"`
3. `<python-cocoindex> memoria.py search "reglas"`
4. `<python-cocoindex> evaluar.py`
5. `git status` en `~/Documents/Codex/Cerebro`
```
