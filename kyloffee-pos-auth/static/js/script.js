document.addEventListener("DOMContentLoaded", () => {
    setupPasswordToggles();
    setupClientValidation();
    setupRoleCards();
});

function setupPasswordToggles() {
    const buttons = document.querySelectorAll(".toggle-password");

    buttons.forEach((button) => {
        button.addEventListener("click", () => {
            const targetId = button.dataset.target;
            const input = document.getElementById(targetId);

            if (!input) return;

            const isPassword = input.type === "password";
            input.type = isPassword ? "text" : "password";
            button.classList.toggle("is-visible", isPassword);
            button.setAttribute(
                "aria-label",
                isPassword ? "Sembunyikan password" : "Tampilkan password"
            );
        });
    });
}

function setupClientValidation() {
    const forms = document.querySelectorAll(".js-auth-form");

    forms.forEach((form) => {
        form.addEventListener("submit", (event) => {
            clearErrors(form);
            const errors = validateForm(form);

            if (errors.length > 0) {
                event.preventDefault();
                errors.forEach(({ field, message }) => showFieldError(form, field, message));
                const firstInvalid = form.querySelector(".is-invalid");
                if (firstInvalid) firstInvalid.focus();
            }
        });
    });
}

function validateForm(form) {
    const errors = [];
    const fullName = form.querySelector("[name='full_name']");
    const email = form.querySelector("[name='email']");
    const password = form.querySelector("[name='password']");
    const invitationCode = form.querySelector("[name='invitation_code']");

    if (fullName && fullName.value.trim() === "") {
        errors.push({ field: "full_name", message: "Nama lengkap wajib diisi." });
    }

    if (email) {
        const emailValue = email.value.trim();
        const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        if (emailValue === "") {
            errors.push({ field: "email", message: "Email wajib diisi." });
        } else if (!emailPattern.test(emailValue)) {
            errors.push({ field: "email", message: "Format email tidak valid." });
        }
    }

    if (password) {
        if (password.value.trim() === "") {
            errors.push({ field: "password", message: "Password wajib diisi." });
        } else if (password.value.length < 6) {
            errors.push({ field: "password", message: "Password minimal 6 karakter." });
        }
    }

    if (invitationCode && invitationCode.value.trim() === "") {
        errors.push({ field: "invitation_code", message: "Kode undangan wajib diisi." });
    }

    return errors;
}

function clearErrors(form) {
    form.querySelectorAll(".field-error").forEach((errorElement) => {
        errorElement.textContent = "";
    });

    form.querySelectorAll(".is-invalid").forEach((input) => {
        input.classList.remove("is-invalid");
        input.removeAttribute("aria-invalid");
    });
}

function showFieldError(form, fieldName, message) {
    const input = form.querySelector(`[name='${fieldName}']`);
    const errorElement = form.querySelector(`[data-error-for='${fieldName}']`);

    if (input) {
        input.classList.add("is-invalid");
        input.setAttribute("aria-invalid", "true");
    }

    if (errorElement) {
        errorElement.textContent = message;
    }
}

function setupRoleCards() {
    const cards = document.querySelectorAll(".js-card-link");

    cards.forEach((card) => {
        const navigate = () => {
            const href = card.dataset.href;
            if (href) window.location.href = href;
        };

        card.addEventListener("click", navigate);
        card.addEventListener("keydown", (event) => {
            if (event.key === "Enter" || event.key === " ") {
                event.preventDefault();
                navigate();
            }
        });
    });
}
