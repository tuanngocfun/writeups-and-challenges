// utils.js - External JS to increase context count

function sanitizeURL(url) {
    // Simulate some fake filtering
    try {
        let qIndex = url.indexOf("?q=");
        if (qIndex === -1) return "";
        return decodeURIComponent(url.substring(qIndex + 3));
    } catch (e) {
        return "";
    }
}

function passToIntermediate(cleanedData) {
    let packaged = wrapInObject(cleanedData); // Pass through object
    setTimeout(() => {
        // Delayed and indirect call
        let handler = getDynamicSink();
        handler(packaged);
    }, 100);
}

function wrapInObject(data) {
    return {
        meta: "info",
        payload: data
    };
}

function getDynamicSink() {
    return function (obj) {
        // Final sink - indirect access
        document.getElementById("debug")?.remove(); // clear past alerts
        let d = document.createElement("div");
        d.id = "debug";
        d.innerHTML = "Debug: " + obj.payload; // 🚨 sink here
        document.body.appendChild(d);
    };
}
