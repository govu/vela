# Vela para Windows 11 x64

Descomprime la carpeta y abre VelaBlood.exe. Para trabajar en otro repositorio, inicia el ejecutable desde esa carpeta con PowerShell `& "C:\ruta\VelaBlood.exe"`. Usa la carpeta de trabajo actual. Mantén Sky.png y fonts junto al ejecutable.

El menú superior abre tus hilos. El engranaje cambia el aspecto. Pulsa el nombre del proveedor para configurar un modelo y Ctrl + Enter para enviar. La aplicación guarda el historial, los borradores y los perfiles por carpeta en %LOCALAPPDATA%\VelaBlood al cerrar normalmente. Los datos locales son texto sin cifrar. Indica solo el nombre de una variable de entorno en el campo de clave. No incluyas secretos en la URL.

Los agentes requieren codex.exe, claude.exe o gemini.exe en PATH y una sesión iniciada. Cada petición CLI inicia una ejecución independiente. Las conexiones HTTP requieren curl de Windows con soporte de variables y un modelo. Solo envían mensajes de chat del mismo proveedor y URL. Probar una conexión hace una petición real que puede tener coste. Git muestra el estado, los últimos commits y las copias de trabajo.

Es una versión preliminar. Espera la respuesta antes de cerrar. No ofrece cancelación de procesos en curso ni vista de cambios línea por línea. No hay resultados de ADEMark para esta compilación.

Compila desde Vela con Blood 0.0.25 mediante `cmd /c .\build-blood.cmd`. Para la prueba privada usa `python headless.py blood` con pywin32 y Pillow. El proyecto de aplicación está en native. El ejecutable anterior Vela.exe corresponde a otra versión.
