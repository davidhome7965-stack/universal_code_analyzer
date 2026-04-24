// ═══════════════════════════════════════════════════
//  Frontend Logic
// ═══════════════════════════════════════════════════

function setExample(url) {
    document.getElementById('inputPath').value = url;
}

function startAnalysis() {
    const inputPath = document.getElementById('inputPath').value.trim();
    const btn = document.getElementById('btnAnalyze');
    const errorBox = document.getElementById('errorBox');
    const progressSection = document.getElementById('progressSection');

    if (!inputPath) {
        showError("Please enter a Git URL or Local Path");
        return;
    }

    // Reset UI
    errorBox.style.display = 'none';
    btn.querySelector('.btn-text').style.display = 'none';
    btn.querySelector('.btn-loader').style.display = 'inline-flex';
    btn.disabled = true;
    progressSection.style.display = 'block';

    // Animate progress
    animateProgress();

    // Call API
    fetch('/api/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ path: inputPath })
    })
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            updateStep(5);
            setProgress(100, "✅ Report Ready! Redirecting...");
            setTimeout(() => {
                window.location.href = '/report/' + data.report_id;
            }, 800);
        } else {
            throw new Error(data.detail || "Analysis failed");
        }
    })
    .catch(err => {
        showError(err.message);
        progressSection.style.display = 'none';
    })
    .finally(() => {
        btn.querySelector('.btn-text').style.display = 'inline';
        btn.querySelector('.btn-loader').style.display = 'none';
        btn.disabled = false;
    });
}

function showError(msg) {
    const errorBox = document.getElementById('errorBox');
    errorBox.textContent = "❌ " + msg;
    errorBox.style.display = 'block';
}

// Progress Animation
let currentStep = 0;
function animateProgress() {
    currentStep = 0;
    const steps = [
        { step: 1, pct: 15, text: "✅ Validating input..." },
        { step: 2, pct: 40, text: "📂 Scanning files..." },
        { step: 3, pct: 65, text: "🔍 Detecting languages & frameworks..." },
        { step: 4, pct: 85, text: "🤖 Running AI analysis..." },
    ];

    steps.forEach((s, i) => {
        setTimeout(() => {
            if (document.getElementById('progressSection').style.display !== 'none') {
                updateStep(s.step);
                setProgress(s.pct, s.text);
            }
        }, (i + 1) * 2500);
    });
}

function updateStep(num) {
    for (let i = 1; i <= 5; i++) {
        const el = document.getElementById('step' + i);
        el.classList.remove('active', 'done');
        if (i < num) el.classList.add('done');
        if (i === num) el.classList.add('active');
    }
}

function setProgress(pct, text) {
    document.getElementById('progressBar').style.width = pct + '%';
    document.getElementById('progressText').textContent = text;
}

// Copy Command (Report Page)
function copyCmd(el) {
    const text = el.textContent.replace('$', '').replace('📋', '').trim();
    navigator.clipboard.writeText(text).then(() => {
        const icon = el.querySelector('.copy-icon');
        icon.textContent = '✅';
        setTimeout(() => { icon.textContent = '📋'; }, 1500);
    });
}

// Enter key submit
document.addEventListener('DOMContentLoaded', () => {
    const input = document.getElementById('inputPath');
    if (input) {
        input.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') startAnalysis();
        });
    }
});