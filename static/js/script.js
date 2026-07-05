document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    const submitBtn = document.getElementById('submit-btn');
    const resultContainer = document.getElementById('result-container');
    const resultText = document.getElementById('result-text');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        // Retrieve and format input values
        const cgpa = parseFloat(document.getElementById('cgpa').value);
        const communication_skills = parseFloat(document.getElementById('communication_skills').value);
        const resume_rating = parseFloat(document.getElementById('resume_rating').value);
        const coding_score = parseFloat(document.getElementById('coding_score').value);
        const placement_attendance = parseFloat(document.getElementById('placement_attendance').value);

        // UI Loading state
        submitBtn.disabled = true;
        submitBtn.textContent = 'Predicting...';
        resultContainer.classList.add('hidden');
        resultContainer.className = 'result-container hidden'; // Reset classes

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    cgpa: cgpa,
                    communication_skills: communication_skills,
                    resume_rating: resume_rating,
                    coding_score: coding_score,
                    placement_attendance: placement_attendance
                })
            });

            const result = await response.json();

            if (result.success) {
                resultContainer.classList.remove('hidden');
                
                if (result.placed === 1) {
                    resultContainer.classList.add('placed');
                    resultText.innerHTML = `Placement Verdict: Placed 🎉`;
                } else {
                    resultContainer.classList.add('not-placed');
                    resultText.innerHTML = `Placement Verdict: Not Placed 😢`;
                }
            } else {
                showError(result.error || 'An unexpected error occurred.');
            }
        } catch (error) {
            console.error('Error:', error);
            showError('Unable to connect to the prediction service.');
        } finally {
            // Restore button state
            submitBtn.disabled = false;
            submitBtn.textContent = 'Predict Status';
        }
    });

    function showError(message) {
        resultContainer.classList.remove('hidden');
        resultContainer.classList.add('not-placed');
        resultText.textContent = message;
    }
});
