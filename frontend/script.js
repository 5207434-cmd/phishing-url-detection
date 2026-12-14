
const form = document.getElementById("url-form");
const urlInput = document.getElementById("url-input");
const checkButton = document.getElementById("check-button");
const resultSection = document.getElementById("result");
const resultMessage = document.getElementById("result-message");
const resultDetails = document.getElementById("result-details");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const url = urlInput.value.trim();

    if (!url) {
        alert("Please enter a URL.");
        return;
    }

    checkButton.disabled = true;
    checkButton.textContent = "Analyzing...";
    resultSection.hidden = false;
    resultMessage.textContent = "Sending URL to the backend...";
    resultDetails.textContent = "";

    try {
        const response = await fetch(
            "http://127.0.0.1:5000/api/analyze",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ url: url })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Request failed.");
        }

        resultMessage.textContent = data.message;

        resultDetails.textContent =
            "Submitted URL: " + data.url + "\n\n" +
            "Classification: " + data.classification + "\n\n" +
            "Extracted Features:\n" +
            Object.entries(data.features)
                .map(([name, value]) => `${name}: ${value}`)
                .join("\n");

    } catch (error) {
        resultMessage.textContent =
            "Could not analyze the URL. " + error.message;

        resultDetails.textContent =
            "Make sure the Flask backend is running on port 5000.";
    } finally {
        checkButton.disabled = false;
        checkButton.textContent = "Check URL";
    }
});
