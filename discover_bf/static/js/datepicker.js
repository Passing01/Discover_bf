// Datepicker initialization
document.addEventListener('DOMContentLoaded', function() {
    const dateInputs = document.querySelectorAll('.datepicker');
    
    dateInputs.forEach(input => {
        flatpickr(input, {
            dateFormat: 'Y-m-d',
            minDate: 'today',
            disable: [
                function(date) {
                    // Disable weekends
                    return (date.getDay() === 0 || date.getDay() === 6);
                }
            ],
            locale: {
                firstDayOfWeek: 1 // Start week on Monday
            }
        });
    });

    // Range datepicker
    const rangePickers = document.querySelectorAll('.date-range-picker');
    rangePickers.forEach(picker => {
        flatpickr(picker, {
            mode: 'range',
            dateFormat: 'Y-m-d',
            minDate: 'today'
        });
    });

    // Booking availability check
    const bookingForms = document.querySelectorAll('.booking-form');
    bookingForms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const checkin = form.querySelector('[name="checkin_date"]');
            const checkout = form.querySelector('[name="checkout_date"]');
            
            if (checkin.value && checkout.value) {
                const checkinDate = new Date(checkin.value);
                const checkoutDate = new Date(checkout.value);
                
                if (checkoutDate <= checkinDate) {
                    e.preventDefault();
                    showNotification('Check-out date must be after check-in date', 'danger');
                }
            }
        });
    });
});

// Room availability function
function checkRoomAvailability(roomId, checkinDate, checkoutDate, callback) {
    const url = `/api/rooms/${roomId}/availability/?checkin=${checkinDate}&checkout=${checkoutDate}`;
    
    makeAjaxRequest(url, 'GET', null, 
        function(response) {
            callback(response.available);
        },
        function(error) {
            console.error('Error checking availability:', error);
            callback(false);
        }
    );
}