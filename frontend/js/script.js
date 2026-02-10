// Data
const themeToggleBtn = document.getElementById('theme-toggle');
const root = document.documentElement;

// Check Local Storage for Theme
const currentTheme = localStorage.getItem('theme');
if (currentTheme) {
    root.setAttribute('data-theme', currentTheme);
}

themeToggleBtn.addEventListener('click', () => {
    const current = root.getAttribute('data-theme');
    if (current === 'dark') {
        root.setAttribute('data-theme', 'light');
        localStorage.setItem('theme', 'light');
    } else {
        root.setAttribute('data-theme', 'dark');
        localStorage.setItem('theme', 'dark');
    }
});

// Donut Chart Implementation - AmCharts 3D Variable Height Pie Chart (Matched to Demo Link)
function renderDonutChart() {
    // Themes begin
    am4core.useTheme(am4themes_animated);
    // Themes end

    // Create chart instance
    var chart = am4core.create("donut-chart-container", am4charts.PieChart3D);
    chart.hiddenState.properties.opacity = 0; // this creates initial fade-in

    // Add data
    chart.data = [
        { label: 'FH Shop', value: 81, color: am4core.color('#05CD99') }, // Green
        { label: 'Doha A to Z', value: 74, color: am4core.color('#48C2FF') }, // Sky Blue
        { label: 'Beirut Mall', value: 61, color: am4core.color('#FFB547') }, // Orange
        { label: 'Qatar Furniture', value: 44, color: am4core.color('#00D0FF') }, // Cyan
        { label: 'Gulf Home Mart', value: 34, color: am4core.color('#A3AED0') }, // Grey/Purple-ish
        { label: 'Arabia Living Store', value: 34, color: am4core.color('#4318FF') }, // Royal Blue
        { label: 'Desert Pearl Furniture', value: 13, color: am4core.color('#FF8F08') } // Deep Orange
    ];

    // Sort data for better 3D cascade effect like in demo
    chart.data.sort((a, b) => b.value - a.value);

    // Add and configure Series
    var series = chart.series.push(new am4charts.PieSeries3D());
    series.dataFields.value = "value";
    series.dataFields.category = "label";
    series.dataFields.depthValue = "value"; // This makes it variable height
    series.colors.list = [
        am4core.color('#05CD99'),
        am4core.color('#48C2FF'),
        am4core.color('#FFB547'),
        am4core.color('#00D0FF'),
        am4core.color('#A3AED0'),
        am4core.color('#4318FF'),
        am4core.color('#FF8F08')
    ];

    // Pie properties matching the AmCharts V4 Variable Height Demo
    // Demo usually has deep depth for 3D effect
    chart.depth = 120;
    chart.angle = 40;

    series.slices.template.cornerRadius = 6;

    // slice properties
    series.slices.template.fillOpacity = 1;
    series.slices.template.stroke = am4core.color("#fff");
    series.slices.template.strokeWidth = 2;
    series.slices.template.strokeOpacity = 1;

    // Labels
    series.labels.template.maxWidth = 100;
    series.labels.template.wrap = true;
    series.labels.template.fontSize = 11;
    series.labels.template.fill = am4core.color("#a3aed0");

    // Ticks
    series.ticks.template.disabled = false;
    series.ticks.template.stroke = am4core.color("#a3aed0");
    series.ticks.template.strokeOpacity = 0.5;

    // Legend
    chart.legend = new am4charts.Legend();
    chart.legend.position = "bottom";
    chart.legend.labels.template.fontSize = 11;
    chart.legend.labels.template.fill = am4core.color("#a3aed0");
    chart.legend.valueLabels.template.disabled = true;

    // Cleanup custom legend
    var legendEl = document.getElementById('donut-legend');
    if (legendEl) {
        legendEl.innerHTML = "";
        legendEl.style.display = "none";
    }

    // Remove any previous center text manually injected
    var container = document.getElementById('donut-chart-container');
    var overlays = container.getElementsByClassName('donut-center-text');
    while (overlays.length > 0) {
        overlays[0].remove();
    }
}

renderDonutChart();

// Update Data for Lists
const topCustomers = [
    { name: 'Doha A to Z', value: 'SAR 6000,163', color: '#48C2FF', percent: 100 },
    { name: 'Qatar Furniture', value: 'SAR 4500,243', color: '#48C2FF', percent: 85 },
    { name: 'Furniture Shop', value: 'SAR 4500,243', color: '#48C2FF', percent: 75 },
    { name: 'Gulf Home Mart', value: 'SAR 3950,324', color: '#48C2FF', percent: 65 },
    { name: 'Desert Pearl Furniture', value: 'SAR 3950,324', color: '#48C2FF', percent: 55 }
];

const topProducts = [
    { name: 'Table Virello', value: 'SAR 6000,163', color: '#48C2FF', percent: 100 },
    { name: 'Chair Novalis', value: 'SAR 4500,243', color: '#48C2FF', percent: 85 },
    { name: 'Velistra - luxury', value: 'SAR 4500,243', color: '#48C2FF', percent: 75 },
    { name: 'Virella premium', value: 'SAR 3950,324', color: '#48C2FF', percent: 65 },
    { name: 'Zestora - flavor', value: 'SAR 3950,324', color: '#48C2FF', percent: 55 }
];

// Function to render progress lists - Modern Bar Style
function renderList(data, elementId, iconClass) {
    const list = document.getElementById(elementId);
    list.innerHTML = '';

    data.forEach((item, index) => {
        const li = document.createElement('li');
        li.className = 'list-item-modern';

        const rank = index + 1;
        // Hex to RGBA transparency for background
        const barBg = `linear-gradient(90deg, rgba(72, 194, 255, 0.1) 0%, rgba(72, 194, 255, 0.3) 100%)`;

        li.innerHTML = `
            <span class="rank-col">${rank}.</span>
            <span class="name-col">${item.name}</span>
            <div class="value-bar-container">
                <div class="percentage-bar" style="width: ${item.percent}%; background: ${barBg};">
                    <div class="bar-content">
                        <span class="bar-value" style="color: #2B3674">${item.value}</span>
                        <div class="bar-icon" style="background: ${item.color}"><i class="${iconClass}"></i></div>
                    </div>
                </div>
            </div>
        `;
        list.appendChild(li);
    });
}

renderList(topCustomers, 'top-customers-list', 'ri-map-pin-user-fill');
renderList(topProducts, 'top-products-list', 'ri-shopping-cart-2-fill');

// Sidebar Toggle Logic
const sidebar = document.querySelector('.sidebar');
const mainContent = document.querySelector('.main-content');
const collapseBtn = document.querySelector('.collapse-btn');

if (collapseBtn) {
    collapseBtn.addEventListener('click', () => {
        sidebar.classList.toggle('collapsed');
        mainContent.classList.toggle('expanded');
    });
}

// --- Stock Popup Logic ---
const stockPopupBtn = document.getElementById('stock-popup-btn');
const stockPopup = document.getElementById('stock-popup');
const closePopupBtn = document.getElementById('close-popup');
let stockChartInitialized = false;

if (stockPopupBtn && stockPopup && closePopupBtn) {
    stockPopupBtn.addEventListener('click', () => {
        stockPopup.classList.add('active');
        if (!stockChartInitialized) {
            renderStockChart();
            stockChartInitialized = true;
        }
    });

    closePopupBtn.addEventListener('click', () => {
        stockPopup.classList.remove('active');
    });

    // Close on clicking overlay
    stockPopup.addEventListener('click', (e) => {
        if (e.target === stockPopup) {
            stockPopup.classList.remove('active');
        }
    });
}

// Render AmCharts Stock Chart
// Demo reference: https://www.amcharts.com/demos/stock-chart/
function renderStockChart() {
    am4core.useTheme(am4themes_dark);
    am4core.useTheme(am4themes_animated);

    var chart = am4core.create("stock-chart-container", am4charts.XYChart);
    chart.padding(0, 15, 0, 15);

    // Load data
    chart.dataSource.url = "https://www.amcharts.com/wp-content/uploads/assets/stock/MSFT.csv";
    chart.dataSource.parser = new am4core.CSVParser();
    chart.dataSource.parser.options.useColumnNames = true;
    chart.dataSource.parser.options.reverse = true;

    // the following line makes value axes to be arranged vertically.
    chart.leftAxesContainer.layout = "vertical";

    // uncomment this line if you want to change order of axes
    //chart.bottomAxesContainer.reverseOrder = true;

    var dateAxis = chart.xAxes.push(new am4charts.DateAxis());
    dateAxis.renderer.grid.template.location = 0;
    dateAxis.renderer.ticks.template.length = 8;
    dateAxis.renderer.ticks.template.strokeOpacity = 0.1;
    dateAxis.renderer.grid.template.disabled = true;
    dateAxis.renderer.ticks.template.disabled = false;
    dateAxis.renderer.ticks.template.strokeOpacity = 0.2;
    dateAxis.renderer.minLabelPosition = 0.01;
    dateAxis.renderer.maxLabelPosition = 0.99;
    dateAxis.keepSelection = true;
    dateAxis.minHeight = 30;

    dateAxis.groupData = true;
    dateAxis.minZoomCount = 5;

    // These two lines makes the axis to be initially zoomed-in
    // dateAxis.start = 0.7;
    // dateAxis.keepSelection = true;

    var valueAxis = chart.yAxes.push(new am4charts.ValueAxis());
    valueAxis.tooltip.disabled = true;
    valueAxis.zIndex = 1;
    valueAxis.renderer.baseGrid.disabled = true;
    // height of axis
    valueAxis.height = am4core.percent(65);

    valueAxis.renderer.gridContainer.background.fill = am4core.color("#000000");
    valueAxis.renderer.gridContainer.background.fillOpacity = 0.05;
    valueAxis.renderer.inside = true;
    valueAxis.renderer.labels.template.verticalCenter = "bottom";
    valueAxis.renderer.labels.template.padding(2, 2, 2, 2);

    //valueAxis.renderer.maxLabelPosition = 0.95;
    valueAxis.renderer.fontSize = "0.8em"

    var series = chart.series.push(new am4charts.CandlestickSeries());
    series.dataFields.dateX = "Date";
    series.dataFields.valueY = "Close";
    series.dataFields.openValueY = "Open";
    series.dataFields.lowValueY = "Low";
    series.dataFields.highValueY = "High";
    series.clustered = false;
    series.tooltipText = "open: {openValueY.value}\nlow: {lowValueY.value}\nhigh: {highValueY.value}\nclose: {valueY.value}";
    series.name = "MSFT";
    series.defaultState.transitionDuration = 0;

    var valueAxis2 = chart.yAxes.push(new am4charts.ValueAxis());
    valueAxis2.tooltip.disabled = true;
    // height of axis
    valueAxis2.height = am4core.percent(35);
    valueAxis2.zIndex = 3
    // this makes gap between panels
    valueAxis2.marginTop = 30;
    valueAxis2.renderer.baseGrid.disabled = true;
    valueAxis2.renderer.inside = true;
    valueAxis2.renderer.labels.template.verticalCenter = "bottom";
    valueAxis2.renderer.labels.template.padding(2, 2, 2, 2);
    //valueAxis.renderer.maxLabelPosition = 0.95;
    valueAxis2.renderer.fontSize = "0.8em"

    valueAxis2.renderer.gridContainer.background.fill = am4core.color("#000000");
    valueAxis2.renderer.gridContainer.background.fillOpacity = 0.05;

    var series2 = chart.series.push(new am4charts.ColumnSeries());
    series2.dataFields.dateX = "Date";
    series2.dataFields.valueY = "Volume";
    series2.yAxis = valueAxis2;
    series2.tooltipText = "{valueY.value}";
    series2.name = "Series 2";
    // volume should be grouped by 4 days in order to avoid disorder
    series2.groupFields.valueY = "sum";
    series2.defaultState.transitionDuration = 0;

    chart.cursor = new am4charts.XYCursor();

    var scrollbarX = new am4charts.XYChartScrollbar();
    scrollbarX.series.push(series);
    scrollbarX.marginBottom = 20;
    scrollbarX.scrollbarChart.xAxes.getIndex(0).minHeight = undefined;
    chart.scrollbarX = scrollbarX;

}

// --- AI Chat Popup Logic ---
const aiPopupBtn = document.getElementById('ai-popup-btn');
const aiPopup = document.getElementById('ai-popup');
const closeAiPopupBtn = document.getElementById('close-ai-popup');

if (aiPopupBtn && aiPopup && closeAiPopupBtn) {
    aiPopupBtn.addEventListener('click', () => {
        aiPopup.classList.add('active');
    });

    closeAiPopupBtn.addEventListener('click', () => {
        aiPopup.classList.remove('active');
    });

    // Close on clicking overlay
    aiPopup.addEventListener('click', (e) => {
        if (e.target === aiPopup) {
            aiPopup.classList.remove('active');
        }
    });
}
 
// ============================================
// CHAT INTEGRATION - Added for chat functionality
// ============================================

// Chat instances
let chatBackend = null;
let audioManager = null;
let chatUI = null;

// Initialize chat when AI popup opens
const originalAiPopupBtn = document.getElementById('ai-popup-btn');
if (originalAiPopupBtn) {
    originalAiPopupBtn.addEventListener('click', () => {
        // Initialize chat on first open
        if (!chatBackend) {
            chatBackend = new ChatBackend();
            audioManager = new AudioManager(chatBackend);
            chatUI = new ChatUI(chatBackend, audioManager);
            console.log('✅ Chat initialized');
        }
    });
}



