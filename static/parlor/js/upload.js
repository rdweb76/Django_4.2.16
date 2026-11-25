
$(document).ready(function () {

    const albumSelect = $('#album_selector');

    const albumName = document.getElementById('id_name');
    const albumCategory = document.getElementById('id_category');
    const albumAddress = document.getElementById('id_address');
    const albumDescription = document.getElementById('id_description');

    // Initialize Select2
    albumSelect.select2({
        placeholder: '-- Search or Select Album --',
        allowClear: true,
        width: '100%'
    });

    // Auto-fill Album Details
    albumSelect.on('change', function () {

        const selectedOption = this.options[this.selectedIndex];

        if (!selectedOption || !selectedOption.value) {

            // No album selected: Clear fields for new album
            albumName.value = '';
            albumCategory.value = 'Bridal';
            albumAddress.value = '';
            albumDescription.value = '';

            return;
        }

        // Existing album selected: Fill details
        albumName.value = selectedOption.dataset.name;
        albumCategory.value = selectedOption.dataset.category;
        albumAddress.value = selectedOption.dataset.address;
        albumDescription.value = selectedOption.dataset.description;

    });

});
