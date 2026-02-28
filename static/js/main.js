// Main JS file for Student Attendance System

document.addEventListener('DOMContentLoaded', function() {
    // Confirmation for delete actions
    const deleteButtons = document.querySelectorAll('.delete-btn');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to delete this?')) {
                e.preventDefault();
            }
        });
    });

    // Form validation
    const forms = document.querySelectorAll('.needs-validation');
    Array.from(forms).forEach(form => {
        form.addEventListener('submit', event => {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        }, false);
    });
});

// Update attendance percentage dynamically
function updateAttendance(studentId) {
    fetch(`/attendance/summary/${studentId}`)
        .then(response => response.json())
        .then(data => {
            const percentageElement = document.getElementById(`perc-${studentId}`);
            if (percentageElement) {
                percentageElement.innerText = `${data.percentage}%`;
                percentageElement.className = `badge bg-${data.percentage >= 75 ? 'success' : data.percentage >= 50 ? 'warning' : 'danger'}`;
            }
        })
        .catch(error => console.error('Error:', error));
}
