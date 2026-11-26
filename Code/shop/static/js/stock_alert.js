document.addEventListener('DOMContentLoaded', function() {
    const rows = document.querySelectorAll('tr');
    rows.forEach(row => {
        const stockColumn = row.querySelector('td.field-stock_quantity');
        if (stockColumn && parseInt(stockColumn.textContent) < 10) {
            alert(`Warning! Low stock: ${stockColumn.textContent}`);
        }
    });
});
