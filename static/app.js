const inputText = document.getElementById('inputText');
const analyzeBtn = document.getElementById('analyzeBtn');
const sampleBtn = document.getElementById('sampleBtn');
const emotionResult = document.getElementById('emotionResult');
const causeResult = document.getElementById('causeResult');
const confidenceResult = document.getElementById('confidenceResult');
const intensityResult = document.getElementById('intensityResult');
const keywordsResult = document.getElementById('keywordsResult');
const summaryResult = document.getElementById('summaryResult');
const statusMessage = document.getElementById('statusMessage');

const sampleText = 'I am sad because I did not get the award.';

function setBusy(message) {
  statusMessage.textContent = message;
  analyzeBtn.disabled = true;
}

function setReady() {
  analyzeBtn.disabled = false;
}

async function analyzeText() {
  const text = inputText.value.trim();
  if (!text) {
    statusMessage.textContent = 'Please enter a sentence before analyzing.';
    return;
  }

  setBusy('Analyzing your sentence...');

  try {
    const response = await fetch('/api/analyze', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text })
    });

    const result = await response.json();
    emotionResult.textContent = result.emotion || '—';
    causeResult.textContent = result.cause || '—';
    confidenceResult.textContent = result.confidence || '—';
    intensityResult.textContent = result.intensity || '—';
    keywordsResult.textContent = (result.keywords && result.keywords.length) ? result.keywords.join(', ') : 'No keywords detected';
    summaryResult.textContent = result.summary || '—';
    statusMessage.textContent = 'Analysis completed successfully.';
  } catch (error) {
    statusMessage.textContent = 'Unable to analyze right now. Please try again.';
  } finally {
    setReady();
  }
}

analyzeBtn.addEventListener('click', analyzeText);
sampleBtn.addEventListener('click', () => {
  inputText.value = sampleText;
  analyzeText();
});
