const menuBtn = document.getElementById('menu-btn');

menuBtn.addEventListener('click', function () {
    document.body.classList.toggle('sidebar-collapsed');
});

// Profile popup — only exists when the user is logged in
const profileBtn = document.getElementById('profile-btn');
const profilePopup = document.getElementById('profile-popup');

if (profileBtn && profilePopup) {
    profileBtn.addEventListener('click', function (event) {
        event.stopPropagation();
        profilePopup.classList.toggle('open');
    });

    document.addEventListener('click', function (event) {
        if (!profilePopup.contains(event.target)) {
            profilePopup.classList.remove('open');
        }
    });
}
