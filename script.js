/**
 * PEOMARIO DIGITAL ENGINE
 * Responsible for dynamic content loading, rendering, and navigation.
 */

class PoemarioEngine {
    constructor() {
        this.bookData = null;
        this.currentSectionIndex = 0;
        
        // DOM Elements
        this.cover = document.getElementById('cover');
        this.viewport = document.getElementById('book-viewport');
        this.pagesContainer = document.getElementById('pages-container');
        this.pageInfo = document.getElementById('page-info');
        this.prevBtn = document.getElementById('prev-btn');
        this.nextBtn = document.getElementById('next-btn');
        this.pageSlider = document.getElementById('page-slider');
        
        this.init();
    }

    async init() {
        this.bookData = BOOK_DATA;
        this.updateMetadata();
        this.setupEventListeners();
        
        // Cargar página guardada
        const savedPage = localStorage.getItem('poemario_current_page');
        if (savedPage !== null) {
            this.currentSectionIndex = parseInt(savedPage);
            this.updateUIPostLoad();
        }
    }

    updateMetadata() {
        if (!this.bookData) return;
        const { metadata } = this.bookData;
        document.getElementById('meta-title').textContent = metadata.title;
        document.getElementById('meta-subtitle').textContent = metadata.subtitle;
        document.getElementById('meta-author').textContent = metadata.author;
        
        // El slider irá de 0 (portada) a N (número de secciones)
        this.pageSlider.max = this.bookData.sections.length;
    }

    updateUIPostLoad() {
        this.pageSlider.value = this.currentSectionIndex;
        if (this.currentSectionIndex > 0) {
            this.startReading(true); // Carga directa sin animación si es persistente
        }
    }

    setupEventListeners() {
        document.getElementById('start-reading').addEventListener('click', () => {
            this.navigate(1);
        });
        
        this.prevBtn.addEventListener('click', () => this.navigate(-1));
        this.nextBtn.addEventListener('click', () => this.navigate(1));
        
        // Slider Input
        this.pageSlider.addEventListener('input', (e) => {
            const index = parseInt(e.target.value);
            this.goToPage(index);
        });

        // Print logic
        document.getElementById('go-to-print').addEventListener('click', () => window.print());
    }

    startReading(immediate = false) {
        if (immediate) {
            this.cover.classList.add('hidden');
            this.viewport.classList.remove('hidden');
            this.renderSection(this.currentSectionIndex - 1);
        } else {
            this.cover.style.opacity = '0';
            this.cover.style.transform = 'scale(1.05)';
            setTimeout(() => {
                this.cover.classList.add('hidden');
                this.viewport.classList.remove('hidden');
                this.renderSection(0);
            }, 800);
        }
    }

    goToPage(index) {
        if (index === 0) {
            this.goHome();
        } else {
            if (this.viewport.classList.contains('hidden')) {
                this.cover.classList.add('hidden');
                this.viewport.classList.remove('hidden');
            }
            this.renderSection(index - 1);
        }
        
        this.currentSectionIndex = index;
        this.pageSlider.value = index;
        localStorage.setItem('poemario_current_page', index);
        this.updateNavigationUI();
    }

    goHome() {
        this.viewport.classList.add('hidden');
        this.cover.classList.remove('hidden');
        this.cover.style.opacity = '1';
        this.cover.style.transform = 'scale(1)';
        
        this.currentSectionIndex = 0;
        this.pageSlider.value = 0;
        localStorage.setItem('poemario_current_page', 0);
        this.updateNavigationUI();
    }

    renderSection(index) {
        if (!this.bookData || index < 0 || index >= this.bookData.sections.length) return;
        
        const section = this.bookData.sections[index];
        this.pagesContainer.innerHTML = '';
        
        const card = document.createElement('article');
        card.className = 'page-card';
        card.id = `section-${section.id}`;
        
        let html = '';
        
        // Lógica de Renderizado Excluyente por Tipo
        if (section.type === 'front-page') {
            html += `
                <div class="front-page-content">
                    <h2 class="chapter-title">${section.title}</h2>
                    <img src="${section.image}" class="author-portrait" alt="Autor">
                    <p class="front-subtitle">${section.subtitle}</p>
                    <div class="elegant-divider"></div>
                    <div class="dedicatory-block">
                        ${section.content.map(line => `<p class="italic-line">${line}</p>`).join('')}
                    </div>
                    <p class="front-author-name">${section.author}</p>
                </div>
            `;
        } else {
            // Páginas normales, prólogo, poemas, etc.
            if (section.title) {
                html += `<h2 class="chapter-title">${section.title}</h2>`;
            }

            if (section.subtitle) {
                html += `<h3 class="chapter-subtitle">${section.subtitle}</h3>`;
            }
            
            if (section.illustration) {
                html += `
                    <div class="illustration-box">
                        <img src="${section.illustration}" class="book-illustration" alt="${section.caption || ''}">
                        ${section.caption ? `<p class="caption">${section.caption}</p>` : ''}
                    </div>
                `;
            }

            if (section.type === 'dedicatory') {
                html += `<div class="dedicatory-text">${section.content.join('<br>')}</div>`;
            } else if (section.type === 'quote-block') {
                html += `
                    <div class="quote-box">
                        <p class="quote-text">"${section.quote}"</p>
                        <p class="right-align"><em>— ${section.author}</em></p>
                    </div>
                `;
            }
            
            if (section.text || section.content || section.stanzas) {
                const contentSource = section.text || section.content || section.stanzas;
                contentSource.forEach((item, i) => {
                    const isFirst = i === 0;
                    const dropCapClass = (isFirst && section.type !== 'image-page') ? 'drop-cap' : '';
                    
                    if (typeof item === 'string') {
                        // Handle simple strings (could be stanzas with \n)
                        const formattedText = item.replace(/\n/g, '<br>');
                        html += `<p class="${dropCapClass}">${formattedText}</p>`;
                    } else if (item.type === 'paragraph') {
                        html += `<p class="${dropCapClass}">${item.text}</p>`;
                    } else if (item.type === 'stanza') {
                        const formattedStanza = item.lines.join('<br>');
                        html += `<p class="${dropCapClass}">${formattedStanza}</p>`;
                    } else if (item.type === 'list') {
                        const tag = item.style === 'numeric' ? 'ol' : 'ul';
                        const listClass = 'elegant-list';
                        html += `<${tag} class="${listClass}">`;
                        item.items.forEach(li => {
                            html += `<li>${li}</li>`;
                        });
                        html += `</${tag}>`;
                    } else if (item.type === 'reference') {
                        html += `<p class="reference-note">${item.text}</p>`;
                    }
                });
            }

            if (section.signature) {
                html += `<p class="signature">${section.signature}</p>`;
            }
            if (section.date) {
                html += `<p class="date-place">${section.date}</p>`;
            }
        }
        
        if (section.reference) {
            html += `<p class="reference-note">${section.reference}</p>`;
        }
        
        card.innerHTML = html;
        this.pagesContainer.appendChild(card);
        
        // Trigger animation
        setTimeout(() => card.classList.add('visible'), 50);
        
        this.updateNavigationUI();
        window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    navigate(direction) {
        const nextIndex = this.currentSectionIndex + direction;
        if (nextIndex >= 0 && nextIndex <= this.bookData.sections.length) {
            this.goToPage(nextIndex);
        }
    }

    updateNavigationUI() {
        const totalPages = this.bookData.sections.length;
        this.prevBtn.disabled = this.currentSectionIndex === 0;
        this.nextBtn.disabled = this.currentSectionIndex === totalPages;
        this.pageInfo.textContent = `${this.currentSectionIndex} / ${totalPages}`;
    }
}

// Initialize on Load
document.addEventListener('DOMContentLoaded', () => {
    window.poemario = new PoemarioEngine();
});