document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('prediction-form');
    
    if(form) {
        form.addEventListener('submit', function(e) {
            // Basic client-side validation is handled by HTML5 attributes
            // This is just a placeholder if more complex JS is needed
            const btn = form.querySelector('button[type="submit"]');
            btn.innerHTML = 'Predicting...';
            btn.disabled = true;
            
            // Allow form to submit naturally
            setTimeout(() => {
                btn.innerHTML = 'Predict Performance';
                btn.disabled = false;
            }, 3000); // Reset button after a short delay in case of error
        });
    }
});
