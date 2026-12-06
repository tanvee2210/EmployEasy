// Auto-dismiss alerts after 5 seconds
document.addEventListener('DOMContentLoaded', function () {
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(function (alert) {
    setTimeout(function () {
      alert.style.transition = 'opacity 0.5s';
      alert.style.opacity = '0';
      setTimeout(() => alert.remove(), 500);
    }, 5000);
  });
});

// Logout confirmation popup
document.addEventListener('DOMContentLoaded', function () {
  const logoutBtn = document.querySelector('.logout-btn');
  const modal = document.getElementById('logout-modal');
  const cancelBtn = document.getElementById('logout-cancel');

  if (logoutBtn && modal) {
    logoutBtn.addEventListener('click', function (e) {
      e.preventDefault();
      e.stopPropagation();
      modal.style.display = 'flex';
    });
  }

  if (cancelBtn && modal) {
    cancelBtn.addEventListener('click', function () {
      modal.style.display = 'none';
    });
  }

  // Close if clicking outside the modal box
  if (modal) {
    modal.addEventListener('click', function (e) {
      if (e.target === modal) {
        modal.style.display = 'none';
      }
    });
  }
});