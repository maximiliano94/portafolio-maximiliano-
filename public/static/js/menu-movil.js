// Cierra el menú móvil después de seleccionar un enlace.
// No intercepta el clic: conserva el ancla, el desplazamiento suave y el teclado.
document.addEventListener("DOMContentLoaded", () => {
  const menu = document.querySelector(".menu-movil");

  if (!menu) {
    return;
  }

  menu.querySelectorAll(".menu-movil-panel a").forEach((enlace) => {
    enlace.addEventListener("click", () => {
      // Se difiere el cierre para que el navegador procese primero la navegación.
      window.setTimeout(() => menu.removeAttribute("open"), 0);
    });
  });
});
