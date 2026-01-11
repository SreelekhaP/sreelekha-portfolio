// Smooth scrolling
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    });
});

// Navbar scroll effect
window.addEventListener('scroll', () => {
    const nav = document.querySelector('.nav');
    if (window.scrollY > 100) {
        nav.style.background = 'rgba(255, 255, 255, 0.15)';
        nav.style.backdropFilter = 'blur(25px)';
    } else {
        nav.style.background = 'rgba(255, 255, 255, 0.1)';
        nav.style.backdropFilter = 'blur(20px)';
    }
});

// Video optimization + autoplay fix
document.addEventListener('DOMContentLoaded', () => {
    const bgVideo = document.getElementById('bg-video');
    
    // Background video autoplay fix for mobile
    const playPromise = bgVideo.play();
    if (playPromise !== undefined) {
        playPromise.catch(e => {
            console.log('Autoplay prevented:', e);
            bgVideo.muted = true;
            bgVideo.play();
        });
    }
    
    // Intersection Observer for project videos
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            const video = entry.target;
            if (entry.isIntersecting) {
                video.play().catch(() => {});
            } else {
                video.pause();
            }
        });
    }, { threshold: 0.1 });
    
    document.querySelectorAll('.demo-video').forEach(video => {
        observer.observe(video);
    });
});

// Parallax effect
window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const hero = document.querySelector('.hero');
    const rate = scrolled * -0.5;
    if (hero) hero.style.transform = `translateY(${rate}px)`;
});
