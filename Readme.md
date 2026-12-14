# SuMuesa-Web — Sistema de Catálogo y Solicitudes de Pedido

Aplicación web desarrollada para **SuMuesa S.A. de C.V. (Organización Sumueblería)** enfocada en la exhibición de su catálogo de muebles, consulta de especificaciones técnicas, gestión de favoritos y envío de solicitudes de pedido o cotización mediante un carrito en sesión **sin pasarela de pagos en línea**[cite: 1, 2, 13].

---

## Características Principales

* **Exploración pública y catálogo filtrable:** Página de inicio con propuesta de valor, accesos por categoría, muebles destacados y catálogo con filtros por categoría, disponibilidad (*Entrega inmediata* o *Sobre pedido*), precio máximo y búsqueda por palabra clave[cite: 1, 2].
* **Ficha técnica por mueble:** Visualización de fotografía, precio base estimado, dimensiones, materiales, acabados disponibles, tiempo estimado de entrega y consulta directa por WhatsApp[cite: 1, 2].
* **Cuentas de cliente y perfil:** Registro, inicio y cierre de sesión, edición de perfil (nombre, apellidos, correo, teléfono y dirección de entrega precargable) y control de acceso por rol[cite: 1, 2, 10].
* **Lista de favoritos:** Guardado y administración de muebles de interés para clientes autenticados[cite: 1, 2].
* **Carrito de cotización en sesión (sin pagos en línea):** Selección de cantidad y acabado deseado, cálculo automático de subtotales y total estimado en MXN, y generación de solicitudes con folio único en estado inicial `Pendiente`[cite: 1, 2, 3].
* **Historial y cancelación de solicitudes:** Consulta de solicitudes enviadas por folio y opción de cancelación mientras permanezcan en estado `Pendiente`[cite: 1, 2].
* **Atención y contacto:** Sección dedicada con datos de atención, horarios y ubicación en *José Ma. Morelos y Pavón 49, Centro, 79560 Santa María del Río, S.L.P.* con enlace directo a Google Maps[cite: 17, 20].
* **Administración en Django Admin:** Gestión de categorías, muebles, solicitudes de pedido/cotización, detalles en línea y actualización de estatus (`Pendiente`, `Confirmado`, `En fabricación`, `Entregado`, `Cancelado`)[cite: 1, 2].

---

## Stack Tecnológico

* **Backend:** Python 3.12 + Django 5.2
* **Frontend:** HTML5 + Django Templates + Tailwind CSS
* **Base de Datos:** PostgreSQL 16 (`postgres:16-alpine`)
* **Contenedores:** Docker y Docker Compose (`SuMuesa_web` y `SuMuesa_db`)[cite: 22]
* **Control de Versiones:** Git y GitHub[cite: 1, 21]

---

## Estructura Modular del Proyecto

```text
SuMuesa-Web/
├── arrancar.bat                # Script de inicio rápido en Windows
├── docker-compose.yml          # Orquestación de contenedores (web + db) y migración automática
├── Dockerfile                  # Imagen base de la aplicación Django
├── manage.py
├── .env.example                # Plantilla de variables de entorno
├── config/                     # Configuración global, settings y rutas principales
├── accounts/                   # Registro, autenticación y perfil de cliente
├── catalog/                    # Categorías, muebles, favoritos y vista de contacto
├── orders/                     # Carrito en sesión, generación de folios, solicitudes y admin
├── static/                     # Archivos estáticos, logotipo e ícono (favicon)
└── templates/                  # Plantillas HTML con identidad visual cálida
```

## Requisitos Previos:

Docker y Docker Compose instalados y en ejecución.Git (para clonar el repositorio).

## Instalación y Ejecución Rápida

Opción 1: Arranque en un solo paso en Windows (arrancar.bat)

1. Clona el repositorio y entra a la carpeta del proyecto:

   ```bash
      git clone [https://github.com/Khalliop3/SuMuesa-Web.git](https://github.com/Khalliop3/SuMuesa-Web.git)
      cd SuMuesa-Web
2. Ejecuta arrancar.bat (con doble clic o desde la terminal):

   ```bash
      arrancar.bat

Este script crea automáticamente el archivo .env a partir de .env.example si aún no existe, construye y levanta los contenedores SuMuesa_db y SuMuesa_web, aplica las migraciones de PostgreSQL de forma automática al iniciar y abre el sitio en tu navegador.

## Instalación y Ejecución con Docker

Opción 2: Ejecución directa con Docker Compose (Windows / Linux / macOS / WSL)

1. **Clonar el repositorio:**
      ```bash
      git clone https://github.com/Khalliop3/SuMuesa-Web.git
      cd SuMuesa-Web
2. **Configurar Variables de Entorno**

   En Windows (CMD / PowerShell):
   
         copy .env.example .env

   En Linux / macOS / WSL / Git Bash:

         cp .env.example .env

3. **Construir y Levantar los Contenedores**

      ```bash
   docker compose up --build -d

4. Verifica que ambos servicios estén activos (Up / healthy):

      ```bash
   docker compose ps

6. **Aplicar Migraciones de Base de Datos**

      ```Bash
   docker compose exec web python manage.py migrate

7. **Crear un Usuario Administrador (Opcional)**

   Genera una cuenta de superusuario para acceder al panel administrativo y cargar categorías o muebles:
      ```Bash
   docker compose exec web python manage.py createsuperuser

8. **Acceder a la Aplicación**

Una vez completados los pasos anteriores, abre tu navegador en:
   
   Sitio público (Inicio y Catálogo): http://localhost:8000/
   
   Panel de Administración (Django Admin): http://localhost:8000/admin/

