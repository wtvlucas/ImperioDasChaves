// ==================== MOBILE MENU TOGGLE ==================== 

const hamburger = document.getElementById('hamburger');
const mobileMenu = document.getElementById('mobileMenu');
const mobileNavLinks = document.querySelectorAll('.mobile-nav-link');

// Toggle mobile menu
hamburger.addEventListener('click', () => {
    hamburger.classList.toggle('active');
    mobileMenu.classList.toggle('active');
});

// Close mobile menu when a link is clicked
mobileNavLinks.forEach(link => {
    link.addEventListener('click', () => {
        hamburger.classList.remove('active');
        mobileMenu.classList.remove('active');
    });
});

// Close mobile menu when clicking outside
document.addEventListener('click', (e) => {
    if (!e.target.closest('.navbar-container') && !e.target.closest('.mobile-menu')) {
        hamburger.classList.remove('active');
        mobileMenu.classList.remove('active');
    }
});

// ==================== CONTACT BUTTON ==================== 

const contactBtn = document.getElementById('contactBtn');

// O botão principal é um link "tel:" — liga diretamente, não precisa de JavaScript.

// ==================== SMOOTH SCROLL FOR NAV LINKS ==================== 

const navLinks = document.querySelectorAll('.nav-link');

navLinks.forEach(link => {
    link.addEventListener('click', (e) => {
        const targetId = link.getAttribute('href');
        // Links para outras páginas (ex.: Zonas nas páginas de zona) seguem normalmente
        if (!targetId.startsWith('#')) return;
        e.preventDefault();
        const targetSection = document.querySelector(targetId);
        
        if (targetSection) {
            targetSection.scrollIntoView({ behavior: 'smooth' });
        }
    });
});

// ==================== SCROLL ANIMATIONS ==================== 

const observerOptions = {
    threshold: 0,
    // Começa a animação um pouco antes de o cartão entrar no ecrã, para nunca se ver o espaço vazio
    rootMargin: '0px 0px 150px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.animation = 'slideUp 0.4s ease-out forwards';
            observer.unobserve(entry.target);
        }
    });
}, observerOptions);

// Observe service cards
const serviceCards = document.querySelectorAll('.service-card');
serviceCards.forEach(card => {
    card.style.opacity = '0';
    observer.observe(card);
});

// ==================== HEADER SCROLL EFFECT ==================== 

const navbar = document.querySelector('.navbar');
let lastScrollTop = 0;

window.addEventListener('scroll', () => {
    let scrollTop = window.pageYOffset || document.documentElement.scrollTop;
    
    // Add shadow effect on scroll
    if (scrollTop > 50) {
        navbar.style.boxShadow = '0 4px 20px rgba(212, 175, 55, 0.15)';
    } else {
        navbar.style.boxShadow = '0 4px 15px rgba(212, 175, 55, 0.1)';
    }
    
    lastScrollTop = scrollTop <= 0 ? 0 : scrollTop;
});

// ==================== SERVICE CARDS HOVER EFFECT ==================== 

serviceCards.forEach(card => {
    card.addEventListener('mouseenter', () => {
        card.style.transform = 'translateY(-10px)';
    });
    
    card.addEventListener('mouseleave', () => {
        card.style.transform = 'translateY(0)';
    });
});

// ==================== PARALLAX EFFECT ON HERO ==================== 

const hero = document.querySelector('.hero');

window.addEventListener('scroll', () => {
    let scrollPosition = window.pageYOffset;
    
    if (scrollPosition < window.innerHeight) {
        hero.style.backgroundPosition = `0% ${scrollPosition * 0.5}px`;
    }
});

// ==================== ACTIVE NAV LINK ON SCROLL ==================== 

window.addEventListener('scroll', () => {
    let current = '';
    
    document.querySelectorAll('section').forEach(section => {
        const sectionTop = section.offsetTop;
        const sectionHeight = section.clientHeight;
        
        if (pageYOffset >= sectionTop - 200) {
            current = section.getAttribute('id');
        }
    });
    
    navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href').slice(1) === current) {
            link.style.color = 'var(--primary-gold)';
        } else {
            link.style.color = 'var(--text-light)';
        }
    });
});

// ==================== PAGE LOAD ANIMATION ==================== 

window.addEventListener('load', () => {
    document.body.style.opacity = '1';
});

// ==================== CONTACT FORM SIMULATION (Optional Enhancement) ==================== 

// Add smooth transitions on page load
document.addEventListener('DOMContentLoaded', () => {
    // Animate logo
    const logo = document.querySelector('.logo');
    if (logo) {
        logo.style.animation = 'pulse 2s ease-in-out infinite';
    }
});

// ==================== ACCESSIBILITY & KEYBOARD NAVIGATION ==================== 

// Allow keyboard navigation
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
        hamburger.classList.remove('active');
        mobileMenu.classList.remove('active');
    }
});


const urlParams = new URLSearchParams(window.location.search);
const cidadeParam = urlParams.get('cidade');

if (cidadeParam) {
    // Formatar a cidade (Primeira letra maiúscula)
    const cidadeFormatada = cidadeParam.charAt(0).toUpperCase() + cidadeParam.slice(1).toLowerCase();
    
    // Atualizar hero subtitle
    const heroSubtitle = document.getElementById('hero-subtitle');
    if (heroSubtitle) {
        heroSubtitle.innerText = `Abertura de Portas 24h em ${cidadeFormatada}`;
    }
    
    // Atualizar footer abertura
    const footerAbertura = document.getElementById('footer-abertura');
    if (footerAbertura) {
        footerAbertura.innerText = `Abertura de Portas 24h em ${cidadeFormatada}`;
    }
    
    // Atualizar page title
    document.title = `Abertura de Portas 24h em ${cidadeFormatada} - Império Das Chaves`;
}

// ==================== CONVERSÕES GOOGLE ADS (cliques em Ligar e WhatsApp) ====================
// Contar conversões não gasta saldo: o Google Ads cobra só os cliques nos anúncios.
// Para ativar: no Google Ads, cria duas ações de conversão do tipo "Website" (contagem: "Uma")
// e cola aqui o "send_to" de cada uma (fica no formato 'AW-17981529245/AbCdEf...').
// Enquanto estiverem vazios, nada é enviado.
const CONVERSOES_ADS = {
    ligar: '',
    whatsapp: ''
};

document.addEventListener('click', (e) => {
    const link = e.target.closest('a[href^="tel:"], a[href*="wa.me/"]');
    if (!link || typeof gtag !== 'function') return;
    const tipo = link.getAttribute('href').startsWith('tel:') ? 'ligar' : 'whatsapp';
    if (CONVERSOES_ADS[tipo]) {
        gtag('event', 'conversion', { send_to: CONVERSOES_ADS[tipo] });
    }
});
