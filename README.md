# Practica-SAST-CodeQL
Analisis estatico de seguridad con CodeQL

### Descripción del diagrama

El diagrama de flujo representa el procedimiento realizado durante la práctica de análisis estático de seguridad (SAST) utilizando CodeQL en GitHub.

Inicialmente, se creó un repositorio público y se agregó el código fuente desarrollado en Python. Posteriormente, se configuró CodeQL mediante Advanced Setup utilizando GitHub Actions y un archivo YAML.

Después se ejecutó el análisis estático, que permitió identificar tres vulnerabilidades: Command Injection, SQL Injection y Flask Debug Mode.

Una vez identificados los problemas, se realizaron las correcciones correspondientes y se ejecutó nuevamente CodeQL para verificar los resultados.

Finalmente, se obtuvieron cero alertas abiertas y se documentaron las correcciones y evidencias de la práctica.
