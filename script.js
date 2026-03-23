// List of countries
const countries = [
    "Afghanistan", "Albania", "Algeria", "Andorra", "Angola", "Argentina", "Armenia", "Australia",
    "Austria", "Azerbaijan", "Bahamas", "Bahrain", "Bangladesh", "Barbados", "Belarus", "Belgium",
    "Belize", "Benin", "Bhutan", "Bolivia", "Bosnia and Herzegovina", "Botswana", "Brazil", "Brunei",
    "Bulgaria", "Burkina Faso", "Burundi", "Cambodia", "Cameroon", "Canada", "Cape Verde", "Central African Republic",
    "Chad", "Chile", "China", "Colombia", "Comoros", "Congo", "Costa Rica", "Croatia",
    "Cuba", "Cyprus", "Czech Republic", "Denmark", "Djibouti", "Dominica", "Dominican Republic", "Ecuador",
    "Egypt", "El Salvador", "Equatorial Guinea", "Eritrea", "Estonia", "Eswatini", "Ethiopia", "Fiji",
    "Finland", "France", "Gabon", "Gambia", "Georgia", "Germany", "Ghana", "Greece",
    "Grenada", "Guatemala", "Guinea", "Guinea-Bissau", "Guyana", "Haiti", "Honduras", "Hungary",
    "Iceland", "India", "Indonesia", "Iran", "Iraq", "Ireland", "Israel", "Italy",
    "Jamaica", "Japan", "Jordan", "Kazakhstan", "Kenya", "Kiribati", "Kosovo", "Kuwait",
    "Kyrgyzstan", "Laos", "Latvia", "Lebanon", "Lesotho", "Liberia", "Libya", "Liechtenstein",
    "Lithuania", "Luxembourg", "Madagascar", "Malawi", "Malaysia", "Maldives", "Mali", "Malta",
    "Marshall Islands", "Mauritania", "Mauritius", "Mexico", "Micronesia", "Moldova", "Monaco", "Mongolia",
    "Montenegro", "Morocco", "Mozambique", "Myanmar", "Namibia", "Nauru", "Nepal", "Netherlands",
    "New Zealand", "Nicaragua", "Niger", "Nigeria", "North Korea", "North Macedonia", "Norway", "Oman",
    "Pakistan", "Palau", "Palestine", "Panama", "Papua New Guinea", "Paraguay", "Peru", "Philippines",
    "Poland", "Portugal", "Qatar", "Romania", "Russia", "Rwanda", "Saint Kitts and Nevis", "Saint Lucia",
    "Saint Vincent and the Grenadines", "Samoa", "San Marino", "Sao Tome and Principe", "Saudi Arabia", "Senegal",
    "Serbia", "Seychelles", "Sierra Leone", "Singapore", "Slovakia", "Slovenia", "Solomon Islands", "Somalia",
    "South Africa", "South Korea", "South Sudan", "Spain", "Sri Lanka", "Sudan", "Suriname", "Sweden",
    "Switzerland", "Syria", "Taiwan", "Tajikistan", "Tanzania", "Thailand", "Timor-Leste", "Togo",
    "Tonga", "Trinidad and Tobago", "Tunisia", "Turkey", "Turkmenistan", "Tuvalu", "Uganda", "Ukraine",
    "United Arab Emirates", "United Kingdom", "United States", "Uruguay", "Uzbekistan", "Vanuatu", "Vatican City",
    "Venezuela", "Vietnam", "Yemen", "Zambia", "Zimbabwe"
];

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    // Only run form-related code if we're on the appointment page
    if (document.getElementById('appointmentForm')) {
        populateCountries();
        setupFormValidation();
    }

    // Smooth scrolling for navigation links
    setupSmoothScrolling();

    // Add animation to service cards on scroll
    setupScrollAnimations();
});

// Populate countries dropdown
function populateCountries() {
    const countrySelect = document.getElementById('countryName');
    if (!countrySelect) return;

    countries.forEach(country => {
        const option = document.createElement('option');
        option.value = country;
        option.textContent = country;
        countrySelect.appendChild(option);
    });
}

// Setup form validation on input
function setupFormValidation() {
    const form = document.getElementById('appointmentForm');
    if (!form) return;

    const inputs = form.querySelectorAll('input, select');

    inputs.forEach(input => {
        input.addEventListener('blur', function() {
            validateField(this);
        });

        input.addEventListener('change', function() {
            validateField(this);
        });
    });

    form.addEventListener('submit', handleFormSubmit);
}

// Validate individual field
function validateField(field) {
    const fieldName = field.name;
    const value = field.value.trim();
    let isValid = true;
    let errorMessage = '';

    switch(fieldName) {
        case 'fullName':
            if (!value) {
                errorMessage = 'Full name is required';
                isValid = false;
            } else if (value.length < 3) {
                errorMessage = 'Full name must be at least 3 characters long';
                isValid = false;
            } else if (!/^[a-zA-Z\s]+$/.test(value)) {
                errorMessage = 'Full name can only contain letters and spaces';
                isValid = false;
            }
            break;

        case 'dateOfBirth':
            if (!value) {
                errorMessage = 'Date of birth is required';
                isValid = false;
            } else {
                const birthDate = new Date(value);
                const today = new Date();
                const age = today.getFullYear() - birthDate.getFullYear();
                if (age < 18) {
                    errorMessage = 'You must be at least 18 years old';
                    isValid = false;
                }
            }
            break;

        case 'countryName':
            if (!value) {
                errorMessage = 'Country name is required';
                isValid = false;
            }
            break;

        case 'nationalId':
            if (!value) {
                errorMessage = 'National ID number is required';
                isValid = false;
            } else if (!/^[a-zA-Z0-9\-]+$/.test(value)) {
                errorMessage = 'National ID can only contain letters, numbers, and hyphens';
                isValid = false;
            } else if (value.length < 4) {
                errorMessage = 'National ID must be at least 4 characters';
                isValid = false;
            }
            break;

        case 'passportNature':
            if (!value) {
                errorMessage = 'Passport type is required';
                isValid = false;
            }
            break;

        case 'phoneNumber':
            if (!value) {
                errorMessage = 'Phone number is required';
                isValid = false;
            } else if (!/^[\d\s\-\+\(\)]+$/.test(value)) {
                errorMessage = 'Phone number contains invalid characters';
                isValid = false;
            } else if (value.replace(/\D/g, '').length < 7) {
                errorMessage = 'Phone number must have at least 7 digits';
                isValid = false;
            }
            break;

        case 'email':
            if (!value) {
                errorMessage = 'Email address is required';
                isValid = false;
            } else {
                const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
                if (!emailRegex.test(value)) {
                    errorMessage = 'Please enter a valid email address';
                    isValid = false;
                }
            }
            break;
    }

    // Update field styling and error message
    const errorSpan = document.getElementById(fieldName + 'Error');
    if (errorSpan) {
        if (isValid) {
            field.classList.remove('error');
            errorSpan.textContent = '';
        } else {
            field.classList.add('error');
            errorSpan.textContent = errorMessage;
        }
    }

    return isValid;
}

// Handle form submission
function handleFormSubmit(e) {
    e.preventDefault();

    const form = document.getElementById('appointmentForm');
    const inputs = form.querySelectorAll('input, select');
    let isFormValid = true;

    // Validate all fields
    inputs.forEach(input => {
        if (!validateField(input)) {
            isFormValid = false;
        }
    });

    if (isFormValid) {
        // Collect form data
        const formData = {
            full_name: document.getElementById('fullName').value,
            date_of_birth: document.getElementById('dateOfBirth').value,
            country_name: document.getElementById('countryName').value,
            national_id: document.getElementById('nationalId').value,
            passport_nature: document.getElementById('passportNature').value,
            phone_number: document.getElementById('phoneNumber').value,
            email: document.getElementById('email').value
        };

        // Submit to backend API
        submitApplication(formData);
    }
}

// Submit application to backend
async function submitApplication(formData) {
    try {
        const response = await fetch('https://immigrations-system.onrender.com/api/applications/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });

        if (response.ok) {
            // Show success message
            showSuccessMessage();
        } else {
            const error = await response.json();
            alert('Error submitting application: ' + (error.detail || 'Unknown error'));
        }
    } catch (error) {
        console.error('Network error:', error);
        alert('Network error. Please check your connection and try again.');
    }
}

// Show success message
function showSuccessMessage() {
    const form = document.getElementById('appointmentForm');
    const successMessage = document.getElementById('successMessage');

    if (form && successMessage) {
        form.style.display = 'none';
        successMessage.style.display = 'block';
    }
}

// Reset form and show form again
function resetForm() {
    const form = document.getElementById('appointmentForm');
    const successMessage = document.getElementById('successMessage');

    if (form && successMessage) {
        form.reset();
        form.style.display = 'block';
        successMessage.style.display = 'none';

        // Clear all error messages and classes
        const inputs = document.querySelectorAll('input, select');
        inputs.forEach(input => {
            input.classList.remove('error');
            const errorSpan = document.getElementById(input.name + 'Error');
            if (errorSpan) {
                errorSpan.textContent = '';
            }
        });
    }
}

// Setup smooth scrolling for navigation
function setupSmoothScrolling() {
    const navLinks = document.querySelectorAll('a[href^="#"]');

    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            const href = this.getAttribute('href');

            // If it's just "#", don't do anything
            if (href === '#') return;

            // If it's an external link (contains .html), let it navigate normally
            if (href.includes('.html')) return;

            e.preventDefault();

            const targetId = href.substring(1);
            const targetElement = document.getElementById(targetId);

            if (targetElement) {
                targetElement.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

// Setup scroll animations
function setupScrollAnimations() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);

    // Observe service cards
    const serviceCards = document.querySelectorAll('.service-card');
    serviceCards.forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(card);
    });

    // Observe region cards
    const regionCards = document.querySelectorAll('.region-card');
    regionCards.forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(card);
    });
}
