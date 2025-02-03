function scanQRCode() {
    const fileInput = document.getElementById('fileInput');
    const resultText = document.getElementById('result');
    const redirectContainer = document.getElementById('redirectContainer');

    console.log("🔍 Scan button clicked");

    if (fileInput.files.length === 0) {
        alert("Please select an image first.");
        return;
    }

    const formData = new FormData();
    formData.append("image", fileInput.files[0]);

    fetch("/scan", {
            method: "POST",
            body: formData
        })
        .then(res => res.json())
        .then(data => {
            console.log("✅ Server response:", data);
            const result = data.result || "No QR code found.";
            resultText.textContent = result;

            if (result.startsWith("http")) {
                redirectContainer.innerHTML = `<a href="${result}" target="_blank" class="btn">Go to Link</a>`;
            } else {
                redirectContainer.innerHTML = "";
            }
        })
        .catch(err => {
            resultText.textContent = "Error while scanning.";
            console.error("❌ Scan error:", err);
        });
}