  // THEME SWITCHER

        const themes = ['gold', 'rose', 'dark'];

        const themeMeta = {

            gold: {
                bodyClass: '',
                btnClass: 'mode-gold',
                icon: '👑',
                label: 'Gold Theme',
                title: 'Current: Gold Theme (Click for Rose)'
            },

            rose: {
                bodyClass: 'theme-rose',
                btnClass: 'mode-rose',
                icon: '🌸',
                label: 'Rose Theme',
                title: 'Current: Rose Theme (Click for Dark)'
            },

            dark: {
                bodyClass: 'theme-dark',
                btnClass: 'mode-dark',
                icon: '🌑',
                label: 'Dark Theme',
                title: 'Current: Dark Theme (Click for Gold)'
            }

        };


        const themeToggleBtn = document.getElementById('themeToggleBtn');
        const themeIcon = document.getElementById('themeIcon');
        const themeLabel = document.getElementById('themeLabel');


        function applyTheme(themeName) {

            const selected = themeMeta[themeName] ? themeName : 'gold';
            const info = themeMeta[selected];

            document.body.classList.remove('theme-rose', 'theme-dark');

            if (info.bodyClass) {
                document.body.classList.add(info.bodyClass);
            }

            themeToggleBtn.classList.remove(
                'mode-gold',
                'mode-rose',
                'mode-dark'
            );

            themeToggleBtn.classList.add(info.btnClass);

            themeIcon.textContent = info.icon;
            themeLabel.textContent = info.label;

            themeToggleBtn.setAttribute('title', info.title);

            themeToggleBtn.dataset.currentTheme = selected;

            try {
                localStorage.setItem('glamGlowTheme', selected);
            } catch (e) {}

        }


        let savedTheme = 'gold';

        try {
            savedTheme = localStorage.getItem('glamGlowTheme') || 'gold';
        } catch (e) {}

        applyTheme(savedTheme);


        themeToggleBtn.addEventListener('click', () => {

            const current = themeToggleBtn.dataset.currentTheme || 'gold';

            const nextIndex = (themes.indexOf(current) + 1) % themes.length;

            applyTheme(themes[nextIndex]);

        });



        // MOBILE NAVIGATION

        const navLinks = document.querySelectorAll('.nav-link');

        const indicator = document.getElementById('navIndicator');

        const mainNav = document.getElementById('mainNav');

        const menuToggle = document.getElementById('menuToggle');


        function toggleMobileMenu(e) {

            e.stopPropagation();

            const isOpen = mainNav.classList.toggle('open');

            menuToggle.textContent = isOpen ? '✕' : '☰';

        }


        function closeMobileMenu() {

            if (mainNav.classList.contains('open')) {

                mainNav.classList.remove('open');

                menuToggle.textContent = '☰';

            }

        }


        menuToggle.addEventListener('click', toggleMobileMenu);


        document.addEventListener('click', (e) => {

            if (
                !mainNav.contains(e.target) &&
                !menuToggle.contains(e.target)
            ) {
                closeMobileMenu();
            }

        });



        // NAVBAR INDICATOR ANIMATION

       


function moveIndicator(activeLink, instant = false) {

    if (!activeLink || !indicator || window.innerWidth <= 768) {
        return;
    }

    const navRect = mainNav.getBoundingClientRect();
    const linkRect = activeLink.getBoundingClientRect();

    const leftPosition = linkRect.left - navRect.left - mainNav.clientLeft;

    indicator.style.transition = instant
        ? 'none'
        : 'transform 0.38s cubic-bezier(0.22, 1, 0.36, 1), width 0.38s cubic-bezier(0.22, 1, 0.36, 1)';

    indicator.style.width = `${activeLink.offsetWidth}px`;
    indicator.style.transform = `translateX(${leftPosition}px)`;

    if (instant) {
        indicator.offsetHeight;
        indicator.style.transition = '';
    }
}


function setActiveLink(targetLink, instant = false) {

    if (!targetLink) return;

    navLinks.forEach(link => link.classList.remove('active'));

    targetLink.classList.add('active');

    moveIndicator(targetLink, instant);
}

// Initial active link
    function initializeNavbar() {
        let currentActive = document.querySelector('.nav-link.active');

        const currentHash = window.location.hash;

        if (currentHash) {
            const hashLink = Array.from(navLinks).find(link =>
                link.getAttribute('href').endsWith(currentHash)
            );

            if (hashLink) {
                currentActive = hashLink;
            }
        }

        if (currentActive) {
            setActiveLink(currentActive, true);
        }
    }

    initializeNavbar();

// Resize
window.addEventListener('resize', () => {

    const currentActive = document.querySelector('.nav-link.active');

    if (currentActive) {
        moveIndicator(currentActive, true);
    }

});

// Navigation click
navLinks.forEach(link => {

    link.addEventListener('click', function() {

        setActiveLink(this, false);

        closeMobileMenu();

    });

});


   