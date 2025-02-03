function generateQRCode() {
    const text = document.getElementById("qrText").value;
    const qrDiv = document.getElementById("qrcode");
    qrDiv.innerHTML = "";
  
    if (!text) {
      alert("Please enter some text.");
      return;
    }
  
    QRCode.toCanvas(document.createElement("canvas"), text, { width: 256 }, (err, canvas) => {
      if (err) return console.error(err);
      qrDiv.appendChild(canvas);
    });
  }
  