<!-- kit 2.0-dev.3 -->
# Test kit settings

The gaps of the kit in this project: document folders and coverage norms. They are set when the kit is
installed - in all kit files at once; not given by the human - the default value. To change - the value here, then
install the kit again; do not edit them in other kit files.

| Key | Value | Default | What it is |
|---|---|---|---|
| `docs` | <!-- SET: docs -->docs<!-- /SET --> | docs | `<docs>` - the documents folder of the project, the kit files are in it too; one folder right in the project root |
| `docs.backend` | <!-- SET: docs.backend -->docs<!-- /SET --> | docs | `<part docs>` of the backend, path from the project root |
| `docs.frontend` | <!-- SET: docs.frontend -->docs<!-- /SET --> | docs | `<part docs>` of the frontend, path from the project root |
| `docs.e2e` | <!-- SET: docs.e2e -->docs<!-- /SET --> | docs | `<part docs>` of e2e, path from the project root |
| `backend.norm.unit` | <!-- SET: backend.norm.unit -->60<!-- /SET --> | 60 | unit test coverage overall, % (`RULES[backend] -> 1. Coverage -> 1.1`) |
| `backend.norm.business` | <!-- SET: backend.norm.business -->80<!-- /SET --> | 80 | business logic coverage, % (`RULES[backend] -> 1. Coverage -> 1.2`) |
| `backend.norm.key-parts` | <!-- SET: backend.norm.key-parts -->80<!-- /SET --> | 80 | key parts coverage, % (`RULES[backend] -> 1. Coverage -> 1.3`) |
| `frontend.norm.unit` | <!-- SET: frontend.norm.unit -->60<!-- /SET --> | 60 | frontend coverage overall, % (`RULES[frontend] -> 1. Coverage -> 1.1`) |
| `frontend.norm.logic` | <!-- SET: frontend.norm.logic -->80<!-- /SET --> | 80 | frontend logic coverage, % (`RULES[frontend] -> 1. Coverage -> 1.2`) |
| `frontend.norm.key-parts` | <!-- SET: frontend.norm.key-parts -->80<!-- /SET --> | 80 | frontend key parts coverage, % (`RULES[frontend] -> 1. Coverage -> 1.3`) |
| `frontend.norm.components` | <!-- SET: frontend.norm.components -->100<!-- /SET --> | 100 | components with logic that have a test, % (`RULES[frontend] -> 1. Coverage -> 1.6`) |
