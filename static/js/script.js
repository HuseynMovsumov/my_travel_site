// Улучшенная функция для исправления карточки с информацией о туре
function fixTourCardLayout() {
    console.log('Запуск функции исправления карточки...');
    
    // Ищем правую колонку - попробуем несколько возможных селекторов
    const rightColumnSelectors = [
        '.col-md-4', 
        '.col-lg-4', 
        '.col-xl-4',
        '[class*="col-"]:last-child',
        '.order-2',
        '.order-last'
    ];
    
    let rightColumn = null;
    for (const selector of rightColumnSelectors) {
        rightColumn = document.querySelector(selector);
        if (rightColumn) {
            console.log('Найдена правая колонка с селектором:', selector);
            break;
        }
    }
    
    if (!rightColumn) {
        console.log('Правая колонка не найдена, ищем любую карточку с информацией о туре');
        // Если не нашли правую колонку, ищем любую карточку, которая может содержать информацию о туре
        const possibleCards = document.querySelectorAll('.card');
        for (const card of possibleCards) {
            if (card.textContent.includes('Цена') || card.textContent.includes('Длительность') || 
                card.textContent.includes('€') || card.textContent.includes('$') || 
                card.textContent.includes('руб') || card.textContent.includes('₽')) {
                applyCardStyles(card);
                return;
            }
        }
        return;
    }
    
    // Ищем карточку в правой колонке
    const card = rightColumn.querySelector('.card');
    if (!card) {
        console.log('Карточка в правой колонке не найдена');
        return;
    }
    
    applyCardStyles(card);
}

// Функция для применения стилей к карточке
function applyCardStyles(card) {
    console.log('Применение стилей к карточке:', card);
    
    // Добавляем класс для карточки
    card.classList.add('tour-info-card');
    
    // Применяем стили к карточке
    Object.assign(card.style, {
        display: 'flex',
        flexDirection: 'column',
        height: '100%'
    });
    
    // Ищем тело карточки
    let cardBody = card.querySelector('.card-body');
    if (!cardBody) {
        // Если нет тела карточки, создаем его
        cardBody = document.createElement('div');
        cardBody.className = 'card-body';
        
        // Перемещаем все дочерние элементы в cardBody
        while (card.firstChild) {
            cardBody.appendChild(card.firstChild);
        }
        
        card.appendChild(cardBody);
    }
    
    // Применяем стили к телу карточки
    Object.assign(cardBody.style, {
        display: 'flex',
        flexDirection: 'column',
        flexGrow: '1'
    });
    
    // Ищем блок с информацией о туре
    let tourInfo = cardBody.querySelector('.tour-info');
    if (!tourInfo) {
        // Если нет блока с информацией, ищем элементы, которые могут содержать информацию
        const possibleInfoElements = cardBody.querySelectorAll('p, ul, ol, div');
        for (const el of possibleInfoElements) {
            if (el.textContent.includes('Цена') || el.textContent.includes('Длительность') || 
                el.textContent.includes('€') || el.textContent.includes('$') || 
                el.textContent.includes('руб') || el.textContent.includes('₽')) {
                tourInfo = el;
                break;
            }
        }
        
        // Если не нашли, используем все содержимое cardBody кроме кнопок
        if (!tourInfo) {
            tourInfo = document.createElement('div');
            tourInfo.className = 'tour-info';
            
            // Копируем все элементы кроме кнопок
            const children = Array.from(cardBody.children);
            for (const child of children) {
                if (!child.classList.contains('btn') && !child.classList.contains('d-grid')) {
                    tourInfo.appendChild(child.cloneNode(true));
                    child.remove();
                }
            }
            
            if (tourInfo.children.length > 0) {
                cardBody.insertBefore(tourInfo, cardBody.firstChild);
            }
        }
    }
    
    // Применяем стили к блоку информации
    if (tourInfo) {
        Object.assign(tourInfo.style, {
            flexGrow: '1',
            marginBottom: '1rem'
        });
    }
    
    // Ищем блок с кнопками
    let buttonContainer = cardBody.querySelector('.d-grid');
    if (!buttonContainer) {
        // Ищем кнопки
        const buttons = cardBody.querySelectorAll('.btn');
        if (buttons.length > 0) {
            buttonContainer = document.createElement('div');
            buttonContainer.className = 'd-grid';
            
            // Перемещаем кнопки в контейнер
            for (const btn of buttons) {
                buttonContainer.appendChild(btn.cloneNode(true));
                btn.remove();
            }
            
            cardBody.appendChild(buttonContainer);
        }
    }
    
    // Применяем стили к контейнеру кнопок
    if (buttonContainer) {
        Object.assign(buttonContainer.style, {
            marginTop: 'auto',
            paddingTop: '1rem'
        });
    }
    
    console.log('Стили успешно применены к карточке');
}

// Функция для увеличения высоты слайдера на 20%
function increaseSliderHeight() {
    const slider = document.querySelector('.hero-slider');
    if (slider) {
        // Получаем текущую высоту
        const currentHeight = slider.offsetHeight;
        // Увеличиваем на 20%
        const newHeight = currentHeight * 1.2;
        slider.style.height = `${newHeight}px`;
        
        // Также обновляем высоту для Swiper
        const swiper = document.querySelector('.main-swiper');
        if (swiper) {
            swiper.style.height = `${newHeight}px`;
        }
    }
}

// Функция для центрирования кнопок "подробнее" на главной странице
function centerDetailButtons() {
    // Находим все кнопки в блоках разделов на главной странице
    const buttons = document.querySelectorAll('.section-content .btn');
    buttons.forEach(button => {
        // Находим родительский элемент кнопки (контейнер содержимого)
        const parent = button.parentElement;
        if (parent) {
            // Применяем стили для центрирования
            parent.style.display = 'flex';
            parent.style.flexDirection = 'column';
            parent.style.alignItems = 'center';
            parent.style.justifyContent = 'center';
            // Также центрируем текст в родительском элементе
            parent.style.textAlign = 'center';
        }
    });
}

// Функция для удаления надписи на странице страны
function removeCountrySubtitle() {
    // Проверяем, находимся ли мы на странице страны
    if (window.location.pathname.includes('/country/')) {
        const subtitle = document.querySelector('.country-hero-subtitle');
        if (subtitle && subtitle.textContent.includes('Страна огней на стыке Европы и Азии')) {
            subtitle.remove();
        }
    }
}

// Основная функция инициализации, которая запускает все исправления
function initializeAll() {
    increaseSliderHeight();
    centerDetailButtons();
    removeCountrySubtitle();
    fixTourCardLayout(); // существующая функция
}

// Запускаем при полной загрузке страницы
document.addEventListener('DOMContentLoaded', function() {
    initializeAll();
});

// Также отслеживаем изменения DOM для динамически подгруженного контента
if (typeof MutationObserver !== 'undefined') {
    const observer = new MutationObserver(function(mutations) {
        let shouldRun = false;
        for (const mutation of mutations) {
            if (mutation.addedNodes.length > 0) {
                shouldRun = true;
                break;
            }
        }
        if (shouldRun) {
            setTimeout(initializeAll, 500);
        }
    });
    
    observer.observe(document.body, {
        childList: true,
        subtree: true
    });
}