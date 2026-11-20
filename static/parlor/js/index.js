     // LIGHTBOX

        const lightboxModal = document.getElementById('lightboxModal');

        const lightboxImg = document.getElementById('lightboxImg');

        const lightboxCaption = document.getElementById('lightboxCaption');

        const lightboxClose = document.getElementById('lightboxClose');


        function openLightbox(src, caption) {

            lightboxImg.src = src;

            lightboxImg.alt = caption || 'Full image';

            lightboxCaption.textContent = caption || '';

            lightboxModal.classList.add('open');

            document.body.style.overflow = 'hidden';

        }


        function closeLightbox() {

            lightboxModal.classList.remove('open');

            lightboxImg.src = '';

            document.body.style.overflow = '';

        }


        document.addEventListener('click', (e) => {

            const trigger = e.target.closest('[data-lightbox-src]');

            if (trigger) {

                openLightbox(
                    trigger.dataset.lightboxSrc,
                    trigger.dataset.lightboxCaption || ''
                );

                return;

            }

            if (e.target === lightboxModal) {
                closeLightbox();
            }

        });


        lightboxClose.addEventListener('click', closeLightbox);


        document.addEventListener('keydown', (e) => {

            if (
                e.key === 'Escape' &&
                lightboxModal.classList.contains('open')
            ) {
                closeLightbox();
            }

        });
