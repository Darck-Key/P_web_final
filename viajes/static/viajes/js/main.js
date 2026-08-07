document.addEventListener('DOMContentLoaded', () => {
    // Activa el tema claro u oscuro guardado en el navegador.
    const themeToggle = document.querySelector('#themeToggle');
    const savedTheme = localStorage.getItem('mythic-theme') || 'dark';

    const applyTheme = (theme) => {
        document.body.dataset.theme = theme;

        if (themeToggle) {
            const icon = themeToggle.querySelector('i');
            const label = themeToggle.querySelector('span');
            const isLight = theme === 'light';

            icon.className = isLight ? 'bi bi-sun' : 'bi bi-moon-stars';
            label.textContent = isLight ? 'Modo oscuro' : 'Modo claro';
        }
    };

    applyTheme(savedTheme);

    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            const nextTheme = document.body.dataset.theme === 'light' ? 'dark' : 'light';
            localStorage.setItem('mythic-theme', nextTheme);
            applyTheme(nextTheme);
        });
    }

    // Marca el enlace activo del menu segun la pagina actual.
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.navbar .nav-link');

    navLinks.forEach((link) => {
        const linkPath = new URL(link.href, window.location.origin).pathname;
        const isHome = currentPath === '/' && linkPath === '/';
        const isCurrent = linkPath !== '/' && currentPath.startsWith(linkPath);

        link.classList.toggle('active', isHome || isCurrent);
    });

    // Agrega un efecto visual cuando el usuario pasa el mouse sobre las tarjetas.
    document.querySelectorAll('.card').forEach((card) => {
        card.addEventListener('mouseenter', () => {
            card.classList.add('card-lit');
        });

        card.addEventListener('mouseleave', () => {
            card.classList.remove('card-lit');
        });
    });

    // Controla la alerta y el modal de aviso en la pagina principal.
    const portalButton = document.querySelector('#portalAlertButton');
    const homeAlertArea = document.querySelector('#homeAlertArea');

    if (portalButton && homeAlertArea && window.bootstrap) {
        portalButton.addEventListener('click', () => {
            homeAlertArea.innerHTML = `
                <div class="alert alert-dark mythic-alert mt-3" role="alert">
                    Portal activado: revisa el aviso antes de reservar tu aventura.
                </div>
            `;

            const modalElement = document.querySelector(`#${portalButton.dataset.modalTarget}`);
            const modal = bootstrap.Modal.getOrCreateInstance(modalElement);
            modal.show();
        });
    }

    // Valida en vivo el formato de todos los campos de correo del sitio.
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
    const emailFields = document.querySelectorAll('[data-email-validation]');

    const updateEmailFeedback = (emailField, showEmptyMessage = false) => {
        const feedback = emailField.parentElement.querySelector('[data-email-feedback]');
        const value = emailField.value.trim();

        if (!feedback) {
            return;
        }

        emailField.classList.remove('email-valid-field', 'email-invalid-field');
        feedback.classList.remove('is-visible', 'email-valid', 'email-invalid');
        emailField.removeAttribute('aria-invalid');

        if (!value && !showEmptyMessage) {
            feedback.textContent = '';
            return;
        }

        const isValid = value !== '' && emailField.validity.valid && emailPattern.test(value);
        emailField.classList.add(isValid ? 'email-valid-field' : 'email-invalid-field');
        emailField.setAttribute('aria-invalid', String(!isValid));
        feedback.classList.add('is-visible', isValid ? 'email-valid' : 'email-invalid');
        feedback.setAttribute('role', isValid ? 'status' : 'alert');
        feedback.textContent = isValid
            ? 'El formato del correo es valido.'
            : 'Correo invalido. Usa un formato como nombre@correo.com.';
    };

    emailFields.forEach((emailField) => {
        emailField.addEventListener('input', () => updateEmailFeedback(emailField));
        emailField.addEventListener('blur', () => updateEmailFeedback(emailField, true));
        emailField.addEventListener('invalid', () => updateEmailFeedback(emailField, true));
    });

    // Muestra una alerta local mientras Django procesa cada formulario.
    document.querySelectorAll('form[data-form-status]').forEach((form) => {
        form.addEventListener('submit', () => {
            const alertBox = document.createElement('div');
            alertBox.className = 'alert alert-dark mythic-alert mt-3';
            alertBox.setAttribute('role', 'alert');
            alertBox.textContent = form.dataset.formStatus;
            form.appendChild(alertBox);
        });
    });

    // Botones de destinos: seleccionan un destino y bajan al formulario de visita.
    const requestButtons = document.querySelectorAll('.destination-request-button');
    const visitFormSection = document.querySelector('#solicitudVisita');
    const destinationSelect = document.querySelector('#destino');

    requestButtons.forEach((button) => {
        button.addEventListener('click', () => {
            if (destinationSelect) {
                destinationSelect.value = button.dataset.destinoId;
            }

            if (visitFormSection) {
                visitFormSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });
});

