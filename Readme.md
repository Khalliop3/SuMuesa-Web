# SuMuesa-Web

Aplicación web desarrollada con **Django**, **PostgreSQL** y **Docker** para una mueblería, enfocada en exhibir el catálogo de muebles con especificaciones claras y gestionar solicitudes de pedido o cotización mediante un carrito sencillo **sin pagos en línea**.

## Alcance del Proyecto
- **Catálogo y consulta:** Navegación por categorías, filtros por disponibilidad (*Entrega inmediata* / *Sobre pedido*) y precio, buscador por palabra clave, fichas de detalle de cada mueble y contacto directo por WhatsApp.
- **Carrito limitado (sin cobro en línea):** Permite seleccionar muebles, ajustar cantidades o acabados y enviar una solicitud de pedido o cotización con notas y datos de entrega; el pago y la logística se coordinan posteriormente con el negocio.
- **Roles:** Visitante, Cliente (favoritos, carrito/solicitudes, historial y cancelación de solicitudes pendientes) y Administrador (gestión de categorías y muebles, actualización de estatus de solicitudes y métricas básicas).
- **Planeación:** 12 sprints semanales (1 entrega por semana) con 15 historias de usuario.

## Stack Tecnológico
- **Backend:** Python 3.12 / Django
- **Frontend:** HTML5, CSS3, JavaScript, Tailwind CSS / Bootstrap y Django Templates
- **Base de Datos:** PostgreSQL 16
- **Contenedores:** Docker y Docker Compose
- **Control de Versiones:** Git y GitHub

## Requisitos Previos
- **Docker** y **Docker Compose** instalados.
- **Git** (opcional para clonar el repositorio).

## Instalación y Ejecución con Docker

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/Khalliop3/SuMuesa-Web.git](https://github.com/Khalliop3/SuMuesa-Web.git)
   cd SuMuesa-Web