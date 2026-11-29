
const predictionData = sessionStorage.getItem("laptopPrediction");

const priceElement = document.getElementById("predicted-price");

if (predictionData) {
    const data = JSON.parse(predictionData);
    const laptop = data.laptop;

    
    priceElement.textContent = new Intl.NumberFormat("en-NG", {
        style: "currency",
        currency: data.currency || "NGN",
        maximumFractionDigits: 2
    }).format(data.estimatedPrice);

   
    document.getElementById("result-brand").textContent =
        laptop.Company || "Not provided";

    document.getElementById("result-model").textContent =
        laptop.Product || "Not provided";

    document.getElementById("result-type").textContent =
        laptop.TypeName || "Not provided";

    document.getElementById("result-processor").textContent =
        laptop.Cpu || "Not provided";

    document.getElementById("result-ram").textContent =
        laptop.Ram || "Not provided";

    document.getElementById("result-storage").textContent =
        laptop.Memory || "Not provided";

  
    document.getElementById("result-speed").textContent =
        "Not provided";

    document.getElementById("result-cores").textContent =
        "Not provided";

} else {
  
    priceElement.textContent = "No prediction available";

    document.getElementById("result-brand").textContent = "—";
    document.getElementById("result-model").textContent = "—";
    document.getElementById("result-type").textContent = "—";
    document.getElementById("result-processor").textContent = "—";
    document.getElementById("result-speed").textContent = "—";
    document.getElementById("result-cores").textContent = "—";
    document.getElementById("result-ram").textContent = "—";
    document.getElementById("result-storage").textContent = "—";
}
