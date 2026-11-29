const predictionData = sessionStorage.getItem("laptopPrediction");

const priceElement = document.getElementById("predicted-price");

const specificationFields = {
Company: "result-brand",
Product: "result-model",
TypeName: "result-type",
Inches: "result-inches",
ScreenResolution: "result-resolution",
Cpu: "result-processor",
Gpu: "result-gpu",
Ram: "result-ram",
Memory: "result-storage",
OpSys: "result-os",
Weight: "result-weight"
};

if (predictionData) {
const data = JSON.parse(predictionData);
const laptop = data.laptop;

priceElement.textContent = new Intl.NumberFormat("en-NG", {
    style: "currency",
    currency: data.currency || "NGN",
    maximumFractionDigits: 2
}).format(data.estimatedPrice);


for (const [field, elementId] of Object.entries(specificationFields)) {
    const element = document.getElementById(elementId);
    const value = laptop[field];

    if (element) {
        if (field === "Inches" && value !== undefined && value !== null && value !== "") {
            element.textContent = `${value} inches`;
        } else if (field === "Weight" && value !== undefined && value !== null && value !== "") {
            element.textContent = `${value} kg`;
        } else {
            element.textContent = value || "Not provided";
        }
    }
}

} else {

priceElement.textContent = "No prediction available";

for (const elementId of Object.values(specificationFields)) {
    const element = document.getElementById(elementId);

    if (element) {
        element.textContent = "—";
    }
}

}