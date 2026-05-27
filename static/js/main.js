/**
 * Fur GroomMed - Main JavaScript
 * Pet Grooming and Veterinary Appointment Booking System
 */

$(document).ready(function() {
    
    // Auto-dismiss alerts after 5 seconds
    setTimeout(function() {
        $('.alert').fadeOut('slow');
    }, 5000);
    
    // Confirm delete actions
    $('form[data-confirm]').on('submit', function(e) {
        var message = $(this).data('confirm') || 'Are you sure?';
        if (!confirm(message)) {
            e.preventDefault();
        }
    });
    
    // Initialize tooltips
    $('[data-toggle="tooltip"]').tooltip();
    
    // Smooth scroll for anchor links
    $('a[href^="#"]').on('click', function(e) {
        e.preventDefault();
        var target = $(this.getAttribute('href'));
        if (target.length) {
            $('html, body').animate({
                scrollTop: target.offset().top - 70
            }, 500);
        }
    });
    
    // Booking form - Check availability (AJAX)
    $('#id_appointment_date, #id_service').on('change', function() {
        var date = $('#id_appointment_date').val();
        var service = $('#id_service').val();
        
        if (date && service) {
            $.ajax({
                url: '/bookings/check-availability/',
                data: {
                    date: date,
                    service: service
                },
                success: function(data) {
                    if (data.available_times) {
                        var $timeSelect = $('#id_appointment_time');
                        var currentValue = $timeSelect.val();
                        
                        // Store all options
                        var allOptions = $timeSelect.find('option').clone();
                        
                        // Clear and rebuild
                        $timeSelect.empty();
                        $timeSelect.append('<option value="">Select a time</option>');
                        
                        // Add available times
                        data.available_times.forEach(function(time) {
                            var option = $('<option></option>')
                                .val(time.value)
                                .text(time.display);
                            if (time.value === currentValue) {
                                option.attr('selected', 'selected');
                            }
                            $timeSelect.append(option);
                        });
                        
                        // Show message if no times available
                        if (data.available_times.length === 0) {
                            $timeSelect.append('<option value="" disabled>No available times</option>');
                        }
                    }
                },
                error: function() {
                    console.log('Error checking availability');
                }
            });
        }
    });
    
    // Smart staff matching - filter preferred staff by selected service
    $('#id_service').on('change', function() {
        var serviceId = $(this).val();
        var $staffSelect = $('#id_preferred_staff');
        
        if (!$staffSelect.length) return;
        
        if (!serviceId) {
            // No service selected — reset to empty
            $staffSelect.empty();
            $staffSelect.append('<option value="">-- No preference --</option>');
            return;
        }
        
        $.ajax({
            url: '/services/api/staff-by-service/',
            data: { service_id: serviceId },
            success: function(data) {
                var currentValue = $staffSelect.val();
                $staffSelect.empty();
                $staffSelect.append('<option value="">-- No preference --</option>');
                
                if (data.staff && data.staff.length > 0) {
                    data.staff.forEach(function(member) {
                        var option = $('<option></option>')
                            .val(member.id)
                            .text(member.name + ' (' + member.role + ')');
                        if (String(member.id) === String(currentValue)) {
                            option.attr('selected', 'selected');
                        }
                        $staffSelect.append(option);
                    });
                } else {
                    $staffSelect.append('<option value="" disabled>No matching staff available</option>');
                }
            },
            error: function() {
                console.log('Error fetching staff for service');
            }
        });
    });
    
    // Form validation feedback
    $('form').on('submit', function() {
        var $form = $(this);
        var $btn = $form.find('button[type="submit"]');
        
        // Disable submit button to prevent double submission
        $btn.prop('disabled', true);
        $btn.html('<i class="fas fa-spinner fa-spin"></i> Processing...');
        
        // Re-enable if form validation fails
        setTimeout(function() {
            $btn.prop('disabled', false);
            $btn.html($btn.data('original-text') || 'Submit');
        }, 3000);
    });
    
    // Store original button text
    $('form button[type="submit"]').each(function() {
        $(this).data('original-text', $(this).html());
    });
    
    // Mobile navigation toggle animation
    $('.navbar-toggler').on('click', function() {
        $(this).toggleClass('active');
    });
    
    // Add active class to current nav item
    var currentPath = window.location.pathname;
    $('.navbar-nav .nav-link').each(function() {
        var linkPath = $(this).attr('href');
        if (currentPath.indexOf(linkPath) !== -1 && linkPath !== '/') {
            $(this).addClass('active');
        }
    });
    
    // Date picker - Set minimum date to today
    var today = new Date().toISOString().split('T')[0];
    $('input[type="date"]').attr('min', today);
    
    // Print booking confirmation
    window.printBooking = function() {
        window.print();
    };
    
});

/**
 * Format currency
 */
function formatCurrency(amount) {
    return '$' + parseFloat(amount).toFixed(2);
}

/**
 * Show loading overlay
 */
function showLoading() {
    $('body').append(
        '<div id="loading-overlay" style="position:fixed;top:0;left:0;width:100%;height:100%;background:rgba(255,255,255,0.8);z-index:9999;display:flex;align-items:center;justify-content:center;">' +
        '<div class="text-center"><i class="fas fa-spinner fa-spin fa-3x text-primary"></i><p class="mt-3">Loading...</p></div>' +
        '</div>'
    );
}

/**
 * Hide loading overlay
 */
function hideLoading() {
    $('#loading-overlay').remove();
}

console.log('Fur GroomMed - Ready!');
