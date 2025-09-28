// C:\my_travel_site\static\admin\js\site_appearance.js

document.addEventListener('DOMContentLoaded', function() {
    // Находим все цветовые поля
    const colorFields = document.querySelectorAll('.colorfield_field');
    
    // Добавляем обработчики событий для каждого цветового поля
    colorFields.forEach(function(field) {
        const input = field.querySelector('input[type="text"]');
        
        // Устанавливаем правильный тип для input
        if (input && input.getAttribute('type') !== 'color') {
            // Создаем временный элемент для предпросмотра цвета
            const colorPreview = document.createElement('div');
            colorPreview.style.width = '30px';
            colorPreview.style.height = '30px';
            colorPreview.style.border = '1px solid #ccc';
            colorPreview.style.borderRadius = '3px';
            colorPreview.style.marginRight = '10px';
            colorPreview.style.display = 'inline-block';
            colorPreview.style.verticalAlign = 'middle';
            
            // Устанавливаем цвет предпросмотра
            colorPreview.style.backgroundColor = input.value;
            
            // Вставляем предпросмотр перед полем ввода
            input.parentNode.insertBefore(colorPreview, input);
            
            // Обновляем предпросмотр при изменении значения
            input.addEventListener('input', function() {
                colorPreview.style.backgroundColor = input.value;
            });
            
            // Добавляем обработчик клика для открытия палитры
            colorPreview.addEventListener('click', function() {
                input.focus();
            });
        }
    });
    
    // Инициализация цветовых полей после загрузки DOM
    if (typeof jQuery !== 'undefined' && jQuery.fn && jQuery.fn.colorpicker) {
        jQuery('.colorfield_field input[type="text"]').colorpicker({
            format: 'hex',
            align: 'left',
            autoInputFallback: false
        });
    }
    
    // Альтернативная инициализация, если colorpicker не доступен
    setTimeout(function() {
        const colorInputs = document.querySelectorAll('.colorfield_field input[type="text"]');
        colorInputs.forEach(function(input) {
            if (!input.hasAttribute('data-colorpicker-id')) {
                input.setAttribute('type', 'color');
            }
        });
    }, 1000);
});