// ==========================================
// SCRIPT.JS - LOGIC HALAMAN UTAMA PORTFOLIO
// ==========================================

document.addEventListener("DOMContentLoaded", function() {
    console.log("Website Portofolio Berhasil Dimuat!");

    // Fitur Smooth Scroll untuk Navigasi (jika ada menu link nanti)
    const links = document.querySelectorAll('a[href^="#"]');
    links.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('href');
            const targetElement = document.querySelector(targetId);

            if (targetElement) {
                targetElement.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Animasi Sederhana saat Scroll (Fade In Section)
    const sections = document.querySelectorAll("section");
    const observerOptions = {
        root: null,
        threshold: 0.1,
    };

    const sectionObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = "1";
                entry.target.style.transform = "translateY(0)";
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    sections.forEach(section => {
        section.style.opacity = "0";
        section.style.transform = "translateY(20px)";
        section.style.transition = "all 0.6s ease-out";
        sectionObserver.observe(section);
    });
});