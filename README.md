# 🔍 Escáner de Puertos TCP en Python

Un escáner simple y profesional hecho en Python para analizar puertos TCP abiertos en un host objetivo. Ideal como primer paso para introducirte en el networking y la ciberseguridad ofensiva.

## 🚀 Características

- ✅ Escaneo de puertos TCP comunes
- ✅ Muestra resultados legibles y organizados
- ✅ Tiempo de espera configurable (timeout)
- ✅ Código claro, comentado y fácil de modificar
- ✅ Ideal para estudiantes de ciberseguridad, redes o pentesting


---


## 📌 Tecnologías utilizadas

- Lenguaje: Python 3
- Módulo estándar: `socket`
- Compatible con Windows, Linux.

---

## 🧠 Objetivos de aprendizaje

Este script te enseña:
- Uso básico de `socket` en Python
- Conexiones TCP y manejo de excepciones
- Escaneo secuencial de puertos
- Principios básicos de reconocimiento activo en redes

---

## 🧠 Requisitos

- Python 3.x
- Módulo `socket` (viene incluido con Python)

---

## 💻 Uso del script

1. Clona el repositorio:

git clone https://github.com/VictorGlass/Escaner-de-Puertos-Simple-en-Python.git
cd Escaner-de-Puertos-Simple-en-Python

2. Ejecuta el script:

python puerto_escanner.py

3. Ingresa la IP o dominio del objetivo cuando se te solicite.

---


Ejemplo de Salida:

=== ESCÁNER DE PUERTOS TCP ===
🔎 Ingresa la IP o dominio a escanear: scanme.nmap.org

Escaneando scanme.nmap.org...

PUERTO 22 [ABIERTO]
PUERTO 23 [CERRADO]
PUERTO 80 [ABIERTO]

---

## Mejoras Posteriores
* Escaneo multihilo.
* Deteccion de servidores por puerto.
* Interfaz grafica.
* Explotar resultados a archivo .txt o .csv.
* Personalizacion avanzada de puertos a escanear.

---

## 🧑‍💻 Autor

Victor Ignacio Carrera Gutierrez | Victor Glass

💼 Enfocado en ciberseguridad, scripting y hacking ético.

---

## 🛡️ Disclaimer

Este script lo he creado con fines estrictamente educativos y de aprendizaje personal.
No lo uses para escanear redes o dispositivos sin autorizacion.
El uso indebido puede violar leyes locales e interlacionales.

No se arriesguen.
