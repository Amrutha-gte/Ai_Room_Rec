// ===============================
// AI Chatbot-style Enhancement
// ===============================
document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector(".retreat-form");
    const button = document.querySelector(".btn-primary");
    const resultCard = document.querySelector(".result-card");
    const resultText = document.querySelector(".result-content p");

    const purposeSelect = document.getElementById("purpose");
    const purposeText = document.getElementById("purpose_text");

    const healthSelect = document.getElementById("health");
    const healthText = document.getElementById("health_text");

    const roomSelect = document.getElementById("room");
    const roomText = document.getElementById("room_text");

    // ===============================
    // Toggle "Other" Text Fields
    // ===============================
    function toggleOther(select, input) {
        if (select.value === "Other") {
            input.style.display = "block";
            input.required = true;
        } else {
            input.style.display = "none";
            input.required = false;
            input.value = "";
        }
    }

    if (purposeSelect) {
        purposeSelect.addEventListener("change", () =>
            toggleOther(purposeSelect, purposeText)
        );
    }

    if (healthSelect) {
        healthSelect.addEventListener("change", () =>
            toggleOther(healthSelect, healthText)
        );
    }

    if (roomSelect) {
        roomSelect.addEventListener("change", () =>
            toggleOther(roomSelect, roomText)
        );
    }

    // ===============================
    // Submit Animation (AI Thinking)
    // ===============================
    if (form && button) {
        form.addEventListener("submit", function () {
            button.innerHTML =
                '<i class="fas fa-spinner fa-spin"></i> AI is analyzing your needs...';
            button.disabled = true;
        });
    }

    // ===============================
    // Typing Effect for AI Response
    // ===============================
    function typeWriter(text, element, speed = 25) {
        element.innerHTML = "";
        let i = 0;

        function typing() {
            if (i < text.length) {
                element.innerHTML += text.charAt(i);
                i++;
                setTimeout(typing, speed);
            }
        }
        typing();
    }

    // ===============================
    // After AI Response is Loaded
    // ===============================
    if (resultCard && resultText) {

        // Smooth scroll like chatbot reply
        resultCard.scrollIntoView({
            behavior: "smooth",
            block: "center"
        });

        const fullText = resultText.innerText;
        typeWriter(fullText, resultText);

        // Re-enable button after typing
        setTimeout(() => {
            button.innerHTML =
                '<i class="fas fa-magic"></i> Get AI Recommendation';
            button.disabled = false;
        }, fullText.length * 25);
    }
});
