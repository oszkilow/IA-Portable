# 🤖 Asistente IA Portable

Una aplicación de Inteligencia Artificial de escritorio, diseñada para ser completamente portable en entornos Linux. Compilada en un único archivo ejecutable para facilitar su uso sin necesidad de instalar dependencias o Python en la máquina destino.

---

## 🚀 Características Principales

* **100% Portable:** Distribuida como un binario ELF autónomo.
* **Ligera y Rápida:** Optimizada para ejecutarse eficientemente en equipos de escritorio (como la serie ThinkCentre).
* **Seguridad Integrada:** Utiliza variables de entorno locales (`.env`) para proteger las API Keys, asegurando que las credenciales no se queden guardadas en el código fuente.
* **Integración con el Escritorio:** Compatible con accesos directos y lanzadores `.desktop` nativos de Linux.

---

## 🛠️ Requisitos Previos

Al ser una aplicación portable, no necesitas instalar Python ni librerías adicionales. Solo requieres:

* Un sistema operativo basado en Linux (Arquitectura de 64 bits).
* Un archivo `.env` válido con tu clave de API del proveedor de Inteligencia Artificial.

---

## 📦 Instalación y Uso

### 1. Preparación de los archivos
Clona este repositorio o descarga directamente el archivo ejecutable `IA_Portable` a tu computadora (se recomienda crear una carpeta específica en tu Escritorio).

### 2. Configuración de credenciales
Por seguridad, el ejecutable necesita leer tu llave privada desde un archivo externo. Crea un archivo llamado `.env` exactamente en la misma carpeta que el ejecutable y añade tu configuración:

```env
API_KEY=tu_clave_secreta_aqui