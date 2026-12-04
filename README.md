
## Diagrama de flujo - Práctica SAST con CodeQL

```mermaid
flowchart TD
    A([INICIO]) --> B["Crear repositorio en GitHub"]
    B --> C["git init"]
    C --> D["git add app.py"]
    D --> E["git commit -m 'Initial commit'"]
    E --> F["git branch -M main"]
    F --> G["git remote add origin URL_REPOSITORIO"]
    G --> H["git push -u origin main"]

    H --> I["Crear .github/workflows/codeql.yml"]
    I --> J["Configurar Advanced Setup"]
    J --> K["Definir acciones CodeQL init@v4 y analyze@v4"]
    K --> L["git add .github/workflows/codeql.yml"]
    L --> M["git commit -m 'Add CodeQL workflow'"]
    M --> N["git push"]

    N --> O["GitHub Actions ejecuta CodeQL"]
    O --> P["Análisis estático de app.py"]
    P --> Q{"¿Se detectaron alertas?"}

    Q -->|Sí: 3 alertas| R["Interpretar resultados de CodeQL"]
    R --> S["Corregir Command Injection"]
    S --> T["Validar IP y utilizar shell=False"]
    T --> U["Corregir SQL Injection"]
    U --> V["Utilizar consultas parametrizadas"]
    V --> W["Corregir Flask Debug Mode"]
    W --> X["Cambiar debug=True por debug=False"]

    X --> Y["git add app.py"]
    Y --> Z["git commit -m 'Fix security vulnerabilities'"]
    Z --> AA["git push"]
    AA --> AB["Ejecutar nuevo análisis CodeQL"]
    AB --> AC{"¿Hay alertas abiertas?"}

    AC -->|Sí| R
    AC -->|No: 0 alertas| AD["Documentar resultados y evidencias"]
    AD --> AE["Elaborar conclusiones"]
    AE --> AF([FIN])

    Q -->|No| AD

    classDef inicio fill:#d1fae5,stroke:#059669,color:#065f46
    classDef comando fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef decision fill:#fef3c7,stroke:#d97706,color:#92400e
    classDef correccion fill:#fee2e2,stroke:#dc2626,color:#991b1b

    class A,AF inicio
    class C,D,E,F,G,H,I,L,M,N,Y,Z,AA comando
    class Q,AC decision
    class R,S,T,U,V,W,X correccion
```
