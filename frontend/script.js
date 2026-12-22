const input = document.getElementById("inputText");
const count = document.getElementById("charCount");
const formatButton = document.getElementById("formatBtn");
const copyButton = document.getElementById("copyBtn");
const statusLine = document.getElementById("status");
const resultBox = document.getElementById("resultBox");

function updateCount() {
  count.textContent = input.value.length.toLocaleString() + " / 5,000";
}

input.addEventListener("input", updateCount);

formatButton.addEventListener("click", async () => {
  const text = input.value.trim();
  if (!text) {
    statusLine.textContent = "Add some text first.";
    input.focus();
    return;
  }

  formatButton.disabled = true;
  formatButton.textContent = "Formatting…";
  statusLine.textContent = "Cleaning and structuring your text…";

  try {
    const response = await fetch("/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text })
    });

    const data = await response.json();
    if (!response.ok) {
      const detail = Array.isArray(data.detail)
        ? data.detail.map((item) => item.msg).join(" ")
        : (data.detail || "The request could not be processed.");
      throw new Error(detail);
    }

    document.getElementById("resultTitle").textContent = data.title;
    document.getElementById("resultSummary").textContent = data.summary;
    document.getElementById("resultOutput").textContent = data.generated;
    resultBox.classList.remove("hidden");
    statusLine.textContent = "Draft cleaned. No new facts or AI-generated text were added.";
    resultBox.scrollIntoView({ behavior: "smooth", block: "start" });
  } catch (error) {
    statusLine.textContent = error.message || "Could not reach the service. Please try again.";
  } finally {
    formatButton.disabled = false;
    formatButton.innerHTML = 'Clean up draft <span aria-hidden="true">→</span>';
  }
});

copyButton.addEventListener("click", async () => {
  const output = document.getElementById("resultOutput").textContent;
  try {
    await navigator.clipboard.writeText(output);
    copyButton.textContent = "Copied";
    window.setTimeout(() => { copyButton.textContent = "Copy draft"; }, 1600);
  } catch {
    statusLine.textContent = "Clipboard access was blocked by this browser. Select the draft text to copy it.";
  }
});

updateCount();
