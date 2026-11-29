
const API_BASE_URL = "https://laptop-price-estimator-rqgg.onrender.com";

const optionFields = {
    Company: ["company", "Select brand"],
    TypeName: ["typeName", "Select laptop type"],
    ScreenResolution: ["screenResolution", "Select screen resolution"],
    Cpu: ["cpu", "Select processor"],
    Gpu: ["gpu", "Select graphics card"],
    Memory: ["memory", "Select storage configuration"],
    OpSys: ["opSys", "Select operating system"]
};

const form = document.getElementById("prediction-form");
const estimateButton = document.getElementById("estimate-button");
const resultPanel = document.getElementById("prediction-result");
const resultTitle = document.getElementById("prediction-title");
const resultMessage = document.getElementById("prediction-message");

function showMessage(title, message, isError = false) {
    resultPanel.hidden = false;
    resultPanel.classList.toggle("is-error", isError);
    resultTitle.textContent = title;
    resultMessage.textContent = message;
}

async function loadOptions() {
    try {
        const response = await fetch(API_BASE_URL + "/options");
        const result = await response.json();

        if (!response.ok || result.status !== "success") {
            throw new Error(result.error || "Could not load laptop options.");
        }

        for (const [field, config] of Object.entries(optionFields)) {
            const [elementId, placeholder] = config;
            const select = document.getElementById(elementId);

            select.replaceChildren(new Option(placeholder, ""));

            for (const value of result.options[field] || []) {
                select.add(new Option(value, value));
            }
        }

        estimateButton.disabled = false;

    } catch (error) {
        showMessage(
            "Options could not be loaded",
            "Make sure the Flask backend is running, then reload this page.",
            true
        );
    }
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const formData = Object.fromEntries(new FormData(form).entries());

    const payload = {
        ...formData,
        Inches: Number(formData.Inches),
        Weight: Number(formData.Weight)
    };

    estimateButton.disabled = true;
    estimateButton.textContent = "Estimating...";
    resultPanel.hidden = true;

    try {
        const response = await fetch(API_BASE_URL + "/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });

        const result = await response.json();

        if (!response.ok || result.status !== "success") {
            throw new Error(
                result.error || "The prediction could not be generated."
            );
        }

 
        const predictionData = {
            estimatedPrice: result.estimated_price_ngn,
            currency: result.currency || "NGN",
            laptop: payload
        };

        sessionStorage.setItem(
            "laptopPrediction",
            JSON.stringify(predictionData)
        );

        window.location.href = "result.html";

    } catch (error) {
        showMessage("Prediction unavailable", error.message, true);

    } finally {
        estimateButton.disabled = false;
        estimateButton.textContent = "Estimate Price";
    }
});

loadOptions();
