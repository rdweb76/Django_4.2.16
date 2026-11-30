
/* ==============================
   Theme Switcher
============================== */

const themeToggle = document.querySelector('.theme-toggle');
const themeLabel = document.querySelector('.theme-label');
const themeSliderIcon = document.querySelector('.theme-slider-icon');

const savedTheme = localStorage.getItem('portfolio-theme') || 'dark';

function updateTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);

    if (themeLabel && themeSliderIcon) {
        if (theme === 'dark') {
            themeLabel.textContent = 'DARK MODE';
            themeSliderIcon.textContent = '🌙';
        } else {
            themeLabel.textContent = 'LIGHT MODE';
            themeSliderIcon.textContent = '☀️';
        }
    }
}

updateTheme(savedTheme);

if (themeToggle) {
    themeToggle.addEventListener('click', function () {
        const currentTheme =
            document.documentElement.getAttribute('data-theme');

        const newTheme = currentTheme === 'dark' ? 'light' : 'dark';

        updateTheme(newTheme);
        localStorage.setItem('portfolio-theme', newTheme);
    });
}


/* ==============================
   Mobile Navbar
============================== */

const navbarToggle = document.querySelector('.navbar-toggle');
const navbarMenu = document.querySelector('.navbar-menu');

if (navbarToggle && navbarMenu) {

    navbarToggle.addEventListener('click', function () {
        const isOpen = navbarMenu.classList.toggle('active');

        navbarToggle.classList.toggle('active');
        navbarToggle.setAttribute('aria-expanded', isOpen);
    });

    document.addEventListener('click', function (event) {
        if (
            !navbarMenu.contains(event.target) &&
            !navbarToggle.contains(event.target)
        ) {
            navbarMenu.classList.remove('active');
            navbarToggle.classList.remove('active');
            navbarToggle.setAttribute('aria-expanded', 'false');
        }
    });

    document.querySelectorAll('.navbar-links a').forEach(function (link) {
        link.addEventListener('click', function () {
            navbarMenu.classList.remove('active');
            navbarToggle.classList.remove('active');
            navbarToggle.setAttribute('aria-expanded', 'false');
        });
    });
}


/* ==============================
   Floating Dots Animation
============================== */

const glowDots = document.querySelectorAll('.glow-dot');

// Random horizontal position
function getRandomPosition() {
    return Math.floor(Math.random() * 96) + '%';
}

// Random starting time for each dot
function setRandomStartTime(dot) {
    const duration = parseFloat(
        getComputedStyle(dot).animationDuration
    ) || 10;

    dot.style.animationDelay =
        '-' + (Math.random() * duration) + 's';
}

// Initial random positions and timings
glowDots.forEach(dot => {

    dot.style.left = getRandomPosition();

    setRandomStartTime(dot);

    // Change position after every animation
    dot.addEventListener('animationiteration', function () {
        dot.style.left = getRandomPosition();
    });
});


/* ==============================
   Random Dot Colors
============================== */

const dotColors = [
    '#ff4d6d',
    '#00c2ff',
    '#a855f7',
    '#22c55e',
    '#ff9f1c',
    '#ec4899',
    '#14b8a6',
    '#facc15',
    '#6366f1',
    '#f97316',
    '#06b6d4',
    '#e879f9',
    '#84cc16',
    '#fb7185',
    '#38bdf8',
    '#c084fc'
];

// Generate random color
function getRandomColor() {
    const randomIndex = Math.floor(
        Math.random() * dotColors.length
    );

    return dotColors[randomIndex];
}

// Apply random color to all dots
glowDots.forEach(dot => {

    dot.style.backgroundColor = getRandomColor();

    // Change color after every animation
    dot.addEventListener('animationiteration', function () {
        dot.style.backgroundColor = getRandomColor();
    });
});
