
// CAMBIAR ENTRE INTERFACES

function mostrar(nombre) {
    document.querySelectorAll(".pagina").forEach(pagina => {
        pagina.classList.remove("activa");
    });

    document.getElementById(nombre).classList.add("activa");

    window.scrollTo(0, 0);
}

// VALIDAR EL FORMULARIO DE INSCRIPCIÓN

document.addEventListener("DOMContentLoaded", function() {

    const formulario = document.querySelector(
        '#registro form'
    );

    if (formulario) {
        formulario.addEventListener("submit", function(evento) {

            const telefono = formulario.querySelector(
                '[name="telefono"]'
            ).value.trim();

            if (!/^\d{10,15}$/.test(telefono)) {
                evento.preventDefault();

                alert(
                    "Escribe un teléfono válido de 10 a 15 dígitos."
                );
            }

        });
    }

});
