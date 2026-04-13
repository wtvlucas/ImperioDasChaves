// ==================== COOKIES CONSENT BANNER ==================== 

document.addEventListener('DOMContentLoaded', function() {
    // Check if user has already made a choice
    const cookieConsent = localStorage.getItem('imperiodaschaves_cookies_consent');
    
    // Only show banner if not accepted or rejected (closed status will show it again)
    if (!cookieConsent || cookieConsent === 'closed') {
        showCookieBanner();
    } else if (cookieConsent === 'accepted') {
        // Enable Google Analytics if user accepted
        enableGoogleAnalytics();
    }
});

function showCookieBanner() {
    const banner = document.getElementById('cookieBanner');
    if (banner) {
        // Add show class with slight delay for smooth animation
        setTimeout(() => {
            banner.classList.add('show');
        }, 300);
    }
}

function hideCookieBanner() {
    const banner = document.getElementById('cookieBanner');
    if (banner) {
        banner.classList.remove('show');
        // Delay removal for animation to complete
        setTimeout(() => {
            banner.style.display = 'none';
        }, 300);
    }
}

function acceptCookies() {
    localStorage.setItem('imperiodaschaves_cookies_consent', 'accepted');
    enableGoogleAnalytics();
    hideCookieBanner();
}

function rejectCookies() {
    localStorage.setItem('imperiodaschaves_cookies_consent', 'rejected');
    hideCookieBanner();
}

function closeBanner() {
    // Don't save to localStorage - banner will show again on next visit
    hideCookieBanner();
}

function enableGoogleAnalytics() {
    // Update Google Tag Manager consent
    window.dataLayer = window.dataLayer || [];
    function gtag() { dataLayer.push(arguments); }
    
    gtag('consent', 'update', {
        'ad_storage': 'granted',
        'ad_user_data': 'granted',
        'ad_personalization': 'granted',
        'analytics_storage': 'granted'
    });
}

// Attach functions to window for inline onclick handlers
window.acceptCookies = acceptCookies;
window.rejectCookies = rejectCookies;
window.closeBanner = closeBanner;
