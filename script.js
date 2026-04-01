document.addEventListener('DOMContentLoaded', () => {
    const startButton = document.getElementById('start-reading');
    const bookCover = document.getElementById('cover');
    const bookPagesSection = document.getElementById('book-pages');

    const pages = document.querySelectorAll('.page');
    const prevBtn = document.getElementById('prev-btn');
    const nextBtn = document.getElementById('next-btn');
    const pageIndicator = document.getElementById('page-indicator');

    const goToPrintBtn = document.getElementById('go-to-print');
    const printView = document.getElementById('print-view');
    const backToCoverBtn = document.getElementById('back-to-cover');
    const printBtn = document.getElementById('print-btn');
    const printPagesContainer = document.getElementById('print-pages-container');

    let currentPage = 0;
    let printPagesGenerated = false;

    startButton.addEventListener('click', () => {
        bookCover.style.opacity = '0';
        bookCover.style.transform = 'scale(1.05)';

        setTimeout(() => {
            bookCover.classList.add('hidden');
            bookPagesSection.classList.remove('hidden');
            updateNavigation();
        }, 1000);
    });

    function updateNavigation() {
        pages.forEach((page, index) => {
            if (index === currentPage) {
                page.classList.add('active');
                page.scrollTop = 0; // Vuelve arriba al cambiar de página
            } else {
                page.classList.remove('active');
            }
        });

        prevBtn.disabled = currentPage === 0;
        nextBtn.disabled = currentPage === pages.length - 1;
        pageIndicator.textContent = `${currentPage + 1} / ${pages.length}`;
    }

    prevBtn.addEventListener('click', () => {
        if (currentPage > 0) {
            currentPage--;
            updateNavigation();
        }
    });

    nextBtn.addEventListener('click', () => {
        if (currentPage < pages.length - 1) {
            currentPage++;
            updateNavigation();
        }
    });

    goToPrintBtn.addEventListener('click', () => {
        bookCover.style.opacity = '0';
        bookCover.style.transform = 'scale(1.05)';

        setTimeout(() => {
            bookCover.classList.add('hidden');
            printView.classList.remove('hidden');
            
            if (!printPagesGenerated) {
                generatePrintPages();
                printPagesGenerated = true;
            }
        }, 1000);
    });

    backToCoverBtn.addEventListener('click', () => {
        printView.classList.add('hidden');
        bookCover.classList.remove('hidden');
        // Pequeño timeout para permitir que display:block tome efecto antes de animar
        setTimeout(() => {
            bookCover.style.opacity = '1';
            bookCover.style.transform = 'scale(1)';
        }, 10);
    });

    printBtn.addEventListener('click', () => {
        window.print();
    });

    function generatePrintPages() {
        printPagesContainer.innerHTML = '';

        // Generar página de portada para PDF
        const a4Cover = document.createElement('div');
        a4Cover.className = 'a4-page a4-cover';
        
        // Clonar el contenido de la portada para imprimirla
        const originalCover = document.getElementById('cover');
        const coverClone = originalCover.cloneNode(true);
        
        // Eliminar los botones de acción para la versión impresa
        const actions = coverClone.querySelector('.cover-actions');
        if (actions) actions.remove();
        
        // Pasar los elementos hijos (overlay y text content)
        while (coverClone.firstChild) {
            a4Cover.appendChild(coverClone.firstChild);
        }
        printPagesContainer.appendChild(a4Cover);

        let pageIndex = 1;

        function createNewA4Page(index) {
            const a4Page = document.createElement('div');
            a4Page.className = 'a4-page';
            
            const contentContainer = document.createElement('div');
            contentContainer.className = 'page-content';
            a4Page.appendChild(contentContainer);

            const pageNumber = document.createElement('div');
            pageNumber.className = 'page-number';
            pageNumber.textContent = String(index);
            a4Page.appendChild(pageNumber);
            
            printPagesContainer.appendChild(a4Page);
            return { a4Page, contentContainer };
        }

        let currentPageObj = createNewA4Page(pageIndex);
        let a4Page = currentPageObj.a4Page;
        let contentContainer = currentPageObj.contentContainer;

        pages.forEach((page) => {
            const innerPage = page.querySelector('.inner-page');
            if (!innerPage) return;

            const children = Array.from(innerPage.cloneNode(true).children);
            
            children.forEach(child => {
                // Verificar si hay forzado de salto de página
                if (child.nodeType === 1 && child.classList.contains('force-page-break')) {
                    // Solo forzamos quiebre si la página actual tiene "contenido real"
                    const hasRealContent = Array.from(contentContainer.children).some(
                        el => el.textContent.trim().length > 0 || el.tagName === 'IMG'
                    );
                    if (hasRealContent) {
                        pageIndex++;
                        const newPageObj = createNewA4Page(pageIndex);
                        a4Page = newPageObj.a4Page;
                        contentContainer = newPageObj.contentContainer;
                    } else {
                        // Si solo hay separadores o espacios en la página actual, la vaciamos para arrancar limpio
                        contentContainer.innerHTML = '';
                    }
                }

                contentContainer.appendChild(child);
                
                // Si al agregar el nodo sobrepasamos la altura estricta de la página
                if (a4Page.scrollHeight > a4Page.clientHeight) {
                    // Jamás dejamos una página completamente en blanco, aunque se desborde visualmente
                    if (contentContainer.childElementCount > 1) {
                        contentContainer.removeChild(child); // Lo quitamos de esta página
                        pageIndex++; // Incrementamos el contador
                        
                        // Creamos una página nueva y asignamos las referencias
                        const newPageObj = createNewA4Page(pageIndex);
                        a4Page = newPageObj.a4Page;
                        contentContainer = newPageObj.contentContainer;
                        
                        // Lo agregamos a la nueva página
                        contentContainer.appendChild(child);
                    }
                }
            });
        });
    }
});