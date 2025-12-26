/** @odoo-module **/


import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.WebsiteGroupOrderError = publicWidget.Widget.extend({
    selector: '#wrapwrap',
    events: {
        'submit #group_order_form': '_onFormSubmit',
        'input #group_order_user_name': '_onInput',
        'input #group_order_user_phone': '_onInput',
    },

    start: function () {
        const urlParams = new URLSearchParams(window.location.search);
        const error = urlParams.get('error');
        if (error === 'Invalid Group Code') {
            this.showErrorPopup();
        }
        return this._super.apply(this, arguments);
    },

    /**
     * Custom validation for Name
     * @param {string} name
     * @returns {boolean}
     */
    validateName: function (name) {
        // Basic requirement: at least 2 characters
        const isValid = !!(name && name.trim().length >= 2);
        this.$('#group_order_user_name').toggleClass('is-invalid', !isValid);
        return isValid;
    },

    /**
     * Custom validation for Phone
     * @param {string} phone
     * @returns {boolean}
     */
    validatePhone: function (phone) {
        // Basic requirement: at least 10 digits (simple regex)
        const phoneRegex = /^[\d\s\+\-\(\)]{10,}$/;
        const isValid = phoneRegex.test(phone);
        this.$('#group_order_user_phone').toggleClass('is-invalid', !isValid);
        return isValid;
    },

    _onInput: function () {
        this._updateSubmitButtonState();
    },

    /**
     * Updates the disabled state of the submit button based on validation.
     */
    _updateSubmitButtonState: function () {
        const $form = this.$('#group_order_form');
        const name = $form.find('#group_order_user_name').val();
        const phone = $form.find('#group_order_user_phone').val();
        const isNameValid = this.validateName(name);
        const isPhoneValid = this.validatePhone(phone);

        $form.find('#group_order_submit').prop('disabled', !(isNameValid && isPhoneValid));
    },

    _onFormSubmit: function (ev) {
        const $form = $(ev.currentTarget);
        const name = $form.find('#group_order_user_name').val();
        const phone = $form.find('#group_order_user_phone').val();
        const $errorDiv = $form.find('#validation_error');

        $errorDiv.addClass('d-none').text('');

        const isNameValid = this.validateName(name);
        const isPhoneValid = this.validatePhone(phone);

        if (!isNameValid || !isPhoneValid) {
            ev.preventDefault();
            let errorMsg = "Please check your inputs:";
            if (!isNameValid) errorMsg += " Name is too short.";
            if (!isPhoneValid) errorMsg += " Phone number is invalid.";

            $errorDiv.text(errorMsg).removeClass('d-none');
            this._updateSubmitButtonState();
        }
    },

    showErrorPopup: function () {
        const message = "Invalid Group Code";

        // Create a premium-looking toast notification, front and center
        const $toast = $(`
            <div class="toast-container position-fixed top-50 start-50 translate-middle p-3" style="z-index: 1080;">
                <div id="errorToast" class="toast hide shadow-lg border-0" role="alert" aria-live="assertive" aria-atomic="true" style="min-width: 300px;">
                    <div class="toast-header bg-danger text-white">
                        <i class="fa fa-exclamation-triangle me-2"></i>
                        <strong class="me-auto">Error</strong>
                        <button type="button" class="btn-close btn-close-white" data-bs-dismiss="toast" aria-label="Close"></button>
                    </div>
                    <div class="toast-body bg-white py-3">
                        ${message}
                    </div>
                </div>
            </div>
        `);

        $('body').append($toast);

        const toastElement = document.getElementById('errorToast');
        // Bootstrap 5 toast initialization
        if (window.bootstrap && window.bootstrap.Toast) {
            const toast = new bootstrap.Toast(toastElement, { autohide: true, delay: 5000 });
            toast.show();
        } else {
            // Fallback for older bootstrap or if bootstrap is not on window
            $toast.find('.toast').addClass('show');
            setTimeout(() => {
                $toast.find('.toast').removeClass('show').addClass('hide');
            }, 5000);
        }
    },
});
