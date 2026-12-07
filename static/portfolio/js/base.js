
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

function closeNavbar() {

    if (!navbarToggle || !navbarMenu) {
        return;
    }

    navbarMenu.classList.remove('active');
    navbarToggle.classList.remove('active');

    navbarToggle.setAttribute('aria-expanded', 'false');
}

if (navbarToggle && navbarMenu) {

    // Open and close navbar
    navbarToggle.addEventListener('click', function () {

        const isOpen = navbarMenu.classList.toggle('active');

        navbarToggle.classList.toggle('active', isOpen);

        navbarToggle.setAttribute('aria-expanded', isOpen);
    });

    // Close navbar when clicking outside
    document.addEventListener('click', function (event) {

        if (
            !navbarMenu.contains(event.target) &&
            !navbarToggle.contains(event.target)
        ) {
            closeNavbar();
        }
    });

   /* ==============================
   Active Navbar Link (Scroll Spy)
============================== */

const navbarLinks = document.querySelectorAll('.navbar-links a[href^="#"]');

const sections = Array.from(navbarLinks)
    .map(link => document.querySelector(link.getAttribute('href')))
    .filter(section => section !== null);

function updateActiveLink() {

    let currentSection = sections[0];

    sections.forEach(section => {
        if (section.getBoundingClientRect().top <= 160) {
            currentSection = section;
        }
    });

    navbarLinks.forEach(link => {
        link.classList.remove('active');

        if (
            currentSection &&
            link.getAttribute('href') === `#${currentSection.id}`
        ) {
            link.classList.add('active');
        }
    });
}

// Page load par bhi active link set hoga
window.addEventListener('load', updateActiveLink);

// Scroll karne par active link update hoga
window.addEventListener('scroll', updateActiveLink);

// Page open hone par
updateActiveLink();

    // Close navbar when pressing Escape
    document.addEventListener('keydown', function (event) {

        if (event.key === 'Escape') {
            closeNavbar();
        }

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
glowDots.forEach(function (dot) {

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

// Apply random colors to all dots
glowDots.forEach(function (dot) {

    dot.style.backgroundColor = getRandomColor();

    // Change color after every animation
    dot.addEventListener('animationiteration', function () {

        dot.style.backgroundColor = getRandomColor();

    });

});
