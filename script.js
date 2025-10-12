// 十字绣追踪器 JavaScript 实现
class CrossStitchTracker {
    constructor() {
        this.width = 28;
        this.height = 38;
        this.cellSize = 22;
        this.rulerSize = 40;
        this.gridData = {}; // {x_y: status} status: 0=未完成, 1=已完成, 2=部分完成
        this.canvas = null;
        this.ctx = null;
        this.currentProject = null;
        
        // 颜色配置
        this.colors = {
            primary: '#4a90e2',
            secondary: '#7ed321',
            accent: '#f5a623',
            background: '#f8f9fa',
            surface: '#ffffff',
            textPrimary: '#2c3e50',
            textSecondary: '#7f8c8d',
            border: '#e1e8ed',
            success: '#27ae60',
            warning: '#f39c12',
            danger: '#e74c3c',
            completed: '#2ecc71',
            partial: '#3498db',
            gridLine: '#ddd'
        };
        
        this.init();
    }
    
    init() {
        // 初始化画布
        this.canvas = document.getElementById('gridCanvas');
        this.ctx = this.canvas.getContext('2d');
        // 覆盖层用于十字准星
        const wrapper = this.canvas.parentElement;
        wrapper.style.position = 'relative';
        this.overlayCanvas = document.createElement('canvas');
        this.overlayCanvas.style.position = 'absolute';
        this.overlayCanvas.style.top = '0';
        this.overlayCanvas.style.left = '0';
        this.overlayCanvas.style.pointerEvents = 'none';
        this.overlayCanvas.width = this.canvas.width;
        this.overlayCanvas.height = this.canvas.height;
        wrapper.appendChild(this.overlayCanvas);
        this.overlayCtx = this.overlayCanvas.getContext('2d');
        
        // 绑定事件
        this.bindEvents();
        
        // 自动保存
        setInterval(() => this.autoSave(), 3000);
    }
    
    bindEvents() {
        // 画布点击事件
        this.canvas.addEventListener('click', (e) => this.onLeftClick(e));
        this.canvas.addEventListener('contextmenu', (e) => {
            e.preventDefault();
            this.onRightClick(e);
        });
        
        // 鼠标移动事件
        this.canvas.addEventListener('mousemove', (e) => this.onMouseMove(e));
        
        // 窗口大小改变事件
        window.addEventListener('resize', () => this.resizeCanvas());
    }
    
    // 页面导航函数
    showHomePage() {
        this.showPage('homePage');
    }
    
    showConfigPage() {
        this.showPage('configPage');
    }
    
    showWorkPage() {
        this.showPage('workPage');
        this.resizeCanvas();
        this.drawGrid();
        this.updateStats();
    }
    
    showPage(pageId) {
        // 隐藏所有页面
        document.querySelectorAll('.page').forEach(page => {
            page.classList.remove('active');
        });
        
        // 显示目标页面
        document.getElementById(pageId).classList.add('active');
    }
    
    // 创建新项目
    createProject() {
        const widthInput = document.getElementById('widthInput');
        const heightInput = document.getElementById('heightInput');
        
        this.width = parseInt(widthInput.value) || 28;
        this.height = parseInt(heightInput.value) || 38;
        
        // 验证输入
        if (this.width < 5 || this.width > 100 || this.height < 5 || this.height > 100) {
            alert('宽度和高度必须在5-100之间！');
            return;
        }
        
        // 清空数据
        this.gridData = {};
        this.currentProject = {
            name: `项目_${new Date().toISOString().slice(0, 19).replace(/[:-]/g, '')}`,
            width: this.width,
            height: this.height,
            created: new Date().toISOString(),
            modified: new Date().toISOString()
        };
        
        this.showWorkPage();
    }
    
    // 调整画布大小
    resizeCanvas() {
        if (!this.canvas) return;
        
        const container = this.canvas.parentElement;
        const totalWidth = this.width * this.cellSize + this.rulerSize;
        const totalHeight = this.height * this.cellSize + this.rulerSize;
        
        // 设置画布尺寸
        this.canvas.width = Math.min(totalWidth, container.clientWidth - 40);
        this.canvas.height = Math.min(totalHeight, container.clientHeight - 40);
        
        // 设置滚动区域
        container.style.overflow = 'auto';

        // 同步覆盖层尺寸
        if (this.overlayCanvas) {
            this.overlayCanvas.width = this.canvas.width;
            this.overlayCanvas.height = this.canvas.height;
        }
    }
    
    // 绘制网格
    drawGrid() {
        if (!this.ctx) return;
        
        // 清空画布
        this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);
        
        const totalWidth = this.width * this.cellSize + this.rulerSize;
        const totalHeight = this.height * this.cellSize + this.rulerSize;
        
        // 设置画布尺寸
        this.canvas.width = totalWidth;
        this.canvas.height = totalHeight;
        // 同步覆盖层尺寸，确保十字线覆盖整个格子画板
        if (this.overlayCanvas) {
            this.overlayCanvas.width = this.canvas.width;
            this.overlayCanvas.height = this.canvas.height;
        }
        
        // 绘制标尺背景
        this.ctx.fillStyle = this.colors.background;
        this.ctx.fillRect(0, 0, this.rulerSize, totalHeight);
        this.ctx.fillRect(0, 0, totalWidth, this.rulerSize);
        
        // 绘制Y轴标尺
        this.ctx.font = 'bold 10px Microsoft YaHei';
        this.ctx.textAlign = 'center';
        this.ctx.textBaseline = 'middle';
        
        for (let i = 0; i <= this.height; i++) {
            const y = this.rulerSize + i * this.cellSize;
            
            if (i % 5 === 0) {
                // 主要刻度线
                this.ctx.strokeStyle = this.colors.primary;
                this.ctx.lineWidth = 2;
                this.ctx.beginPath();
                this.ctx.moveTo(0, y);
                this.ctx.lineTo(this.rulerSize, y);
                this.ctx.stroke();
                
                if (i > 0) {
                    // 数字标签
                    this.ctx.fillStyle = this.colors.textPrimary;
                    this.ctx.fillText(i.toString(), 20, y - this.cellSize / 2);
                }
            } else {
                // 次要刻度线
                this.ctx.strokeStyle = this.colors.border;
                this.ctx.lineWidth = 1;
                this.ctx.beginPath();
                this.ctx.moveTo(this.rulerSize - 15, y);
                this.ctx.lineTo(this.rulerSize, y);
                this.ctx.stroke();
            }
        }
        
        // 绘制X轴标尺
        for (let i = 0; i <= this.width; i++) {
            const x = this.rulerSize + i * this.cellSize;
            
            if (i % 5 === 0) {
                // 主要刻度线
                this.ctx.strokeStyle = this.colors.primary;
                this.ctx.lineWidth = 2;
                this.ctx.beginPath();
                this.ctx.moveTo(x, 0);
                this.ctx.lineTo(x, this.rulerSize);
                this.ctx.stroke();
                
                if (i > 0) {
                    // 数字标签
                    this.ctx.fillStyle = this.colors.textPrimary;
                    this.ctx.fillText(i.toString(), x - this.cellSize / 2, 20);
                }
            } else {
                // 次要刻度线
                this.ctx.strokeStyle = this.colors.border;
                this.ctx.lineWidth = 1;
                this.ctx.beginPath();
                this.ctx.moveTo(x, this.rulerSize - 15);
                this.ctx.lineTo(x, this.rulerSize);
                this.ctx.stroke();
            }
        }
        
        // 绘制网格格子
        for (let y = 0; y < this.height; y++) {
            for (let x = 0; x < this.width; x++) {
                this.drawCell(x, y);
            }
        }
    }
    
    // 绘制单个格子
    drawCell(x, y) {
        const x1 = this.rulerSize + x * this.cellSize;
        const y1 = this.rulerSize + y * this.cellSize;
        const x2 = x1 + this.cellSize;
        const y2 = y1 + this.cellSize;
        
        // 获取格子状态
        const status = this.gridData[`${x}_${y}`] || 0;
        
        // 设置颜色和样式
        let fillColor, strokeColor, lineWidth;
        
        if (status === 1) { // 已完成
            fillColor = this.colors.completed;
            strokeColor = '#229954';
            lineWidth = 2;
        } else if (status === 2) { // 部分完成
            fillColor = this.colors.partial;
            strokeColor = '#357abd';
            lineWidth = 2;
        } else { // 未完成
            fillColor = '#ffffff';
            strokeColor = this.colors.border;
            lineWidth = 1;
        }
        
        // 绘制格子
        this.ctx.fillStyle = fillColor;
        this.ctx.fillRect(x1, y1, this.cellSize, this.cellSize);
        
        this.ctx.strokeStyle = strokeColor;
        this.ctx.lineWidth = lineWidth;
        this.ctx.strokeRect(x1, y1, this.cellSize, this.cellSize);
        
        // 绘制标记
        this.ctx.font = 'bold 12px Microsoft YaHei';
        this.ctx.textAlign = 'center';
        this.ctx.textBaseline = 'middle';
        this.ctx.fillStyle = 'white';
        
        const centerX = x1 + this.cellSize / 2;
        const centerY = y1 + this.cellSize / 2;
        
        if (status === 1) {
            this.ctx.fillText('✓', centerX, centerY);
        } else if (status === 2) {
            this.ctx.fillText('◐', centerX, centerY);
        }
        
        // 绘制每5行/列的粗边框
        if (x % 5 === 0) {
            this.ctx.strokeStyle = this.colors.primary;
            this.ctx.lineWidth = 2;
            this.ctx.beginPath();
            this.ctx.moveTo(x1, y1);
            this.ctx.lineTo(x1, y2);
            this.ctx.stroke();
        }
        
        if (y % 5 === 0) {
            this.ctx.strokeStyle = this.colors.primary;
            this.ctx.lineWidth = 2;
            this.ctx.beginPath();
            this.ctx.moveTo(x1, y1);
            this.ctx.lineTo(x2, y1);
            this.ctx.stroke();
        }
    }
    
    // 根据坐标获取格子位置
    getCellFromCoords(clientX, clientY) {
        const rect = this.canvas.getBoundingClientRect();
        const x = clientX - rect.left;
        const y = clientY - rect.top;
        
        if (x < this.rulerSize || y < this.rulerSize) {
            return null;
        }
        
        const cellX = Math.floor((x - this.rulerSize) / this.cellSize);
        const cellY = Math.floor((y - this.rulerSize) / this.cellSize);
        
        if (cellX >= 0 && cellX < this.width && cellY >= 0 && cellY < this.height) {
            return { x: cellX, y: cellY };
        }
        
        return null;
    }
    
    // 左键点击事件
    onLeftClick(event) {
        const cell = this.getCellFromCoords(event.clientX, event.clientY);
        if (!cell) return;
        
        const key = `${cell.x}_${cell.y}`;
        const currentStatus = this.gridData[key] || 0;
        
        // 切换状态：未完成 -> 已完成 -> 未完成
        const newStatus = currentStatus === 1 ? 0 : 1;
        this.gridData[key] = newStatus;
        
        // 重新绘制整个网格以正确刷新共享边框
        this.drawGrid();
        this.updateStats();
        this.updateLastSelected(cell.x, cell.y);
        this.addClickEffect(event.clientX, event.clientY, this.colors.completed);
    }
    
    // 右键点击事件
    onRightClick(event) {
        const cell = this.getCellFromCoords(event.clientX, event.clientY);
        if (!cell) return;
        
        const key = `${cell.x}_${cell.y}`;
        const currentStatus = this.gridData[key] || 0;
        
        // 切换状态：未完成 -> 部分完成 -> 未完成
        const newStatus = currentStatus === 2 ? 0 : 2;
        this.gridData[key] = newStatus;
        
        // 重新绘制整个网格以正确刷新共享边框
        this.drawGrid();
        this.updateStats();
        this.updateLastSelected(cell.x, cell.y);
        this.addClickEffect(event.clientX, event.clientY, this.colors.partial);
    }
    
    // 鼠标移动事件
    onMouseMove(event) {
        const cell = this.getCellFromCoords(event.clientX, event.clientY);
        this.canvas.style.cursor = cell ? 'pointer' : 'default';
        if (cell) {
            this.drawCrosshair(cell.x, cell.y);
        } else {
            this.clearOverlay();
        }
    }
    
    // 添加点击效果
    addClickEffect(clientX, clientY, color) {
        const effect = document.createElement('div');
        effect.style.position = 'fixed';
        effect.style.left = clientX + 'px';
        effect.style.top = clientY + 'px';
        effect.style.width = '20px';
        effect.style.height = '20px';
        effect.style.backgroundColor = color;
        effect.style.borderRadius = '50%';
        effect.style.pointerEvents = 'none';
        effect.style.zIndex = '9999';
        effect.style.transform = 'translate(-50%, -50%)';
        effect.style.animation = 'clickEffect 0.6s ease-out forwards';
        
        document.body.appendChild(effect);
        
        setTimeout(() => {
            document.body.removeChild(effect);
        }, 600);
    }
    
    // 更新统计信息
    updateStats() {
        const totalCells = this.width * this.height;
        let completedCells = 0;
        let partialCells = 0;
        
        Object.values(this.gridData).forEach(status => {
            if (status === 1) completedCells++;
            else if (status === 2) partialCells++;
        });
        
        const completionRate = Math.round((completedCells / totalCells) * 100);
        
        document.getElementById('totalCells').textContent = totalCells;
        document.getElementById('completedCells').textContent = completedCells;
        document.getElementById('partialCells').textContent = partialCells;
        document.getElementById('completionRate').textContent = completionRate + '%';
    }
    
    // 保存项目
    saveProject() {
        if (!this.currentProject) {
            alert('没有当前项目可保存！');
            return;
        }
        
        const projectData = {
            ...this.currentProject,
            gridData: this.gridData,
            modified: new Date().toISOString()
        };
        
        const dataStr = JSON.stringify(projectData, null, 2);
        const dataBlob = new Blob([dataStr], { type: 'application/json' });
        
        const link = document.createElement('a');
        link.href = URL.createObjectURL(dataBlob);
        link.download = `${this.currentProject.name}.json`;
        link.click();
        
        alert('项目已保存！');
    }
    
    // 加载项目
    loadProject() {
        document.getElementById('fileInput').click();
    }
    
    // 处理文件加载
    handleFileLoad(event) {
        const file = event.target.files[0];
        if (!file) return;
        
        const reader = new FileReader();
        reader.onload = (e) => {
            try {
                const projectData = JSON.parse(e.target.result);
                
                this.currentProject = projectData;
                this.width = projectData.width || 28;
                this.height = projectData.height || 38;
                this.gridData = projectData.gridData || {};
                
                this.showWorkPage();
                alert('项目加载成功！');
            } catch (error) {
                alert('文件格式错误！');
            }
        };
        reader.readAsText(file);
    }
    
    // 清空网格
    clearGrid() {
        if (confirm('确定要清空所有网格吗？此操作不可撤销。')) {
            this.gridData = {};
            this.drawGrid();
            this.updateStats();
            this.autoSave();
            alert('网格已清空！');
        }
    }
    
    // 随机一点
    randomPoint() {
        const x = Math.floor(Math.random() * this.width);
        const y = Math.floor(Math.random() * this.height);
        const key = `${x}_${y}`;
        
        this.gridData[key] = 2; // 设置为完成状态 (蓝色)
        
        this.drawGrid();
        this.updateStats();
        this.autoSave();
        this.updateLastSelected(x, y);
        
        // alert(`已随机选择点 (${x}, ${y}) 并将其设置为蓝色！`);
    }

    // 十字准星绘制
    drawCrosshair(cellX, cellY) {
        if (!this.overlayCtx) return;
        const ctx = this.overlayCtx;
        this.clearOverlay();
        ctx.strokeStyle = '#ff0000'; // 红色
        ctx.lineWidth = 1.5;

        const centerX = this.rulerSize + cellX * this.cellSize + this.cellSize / 2;
        const centerY = this.rulerSize + cellY * this.cellSize + this.cellSize / 2;
        const gridLeft = this.rulerSize;
        const gridTop = this.rulerSize;
        const gridRight = this.rulerSize + this.width * this.cellSize;
        const gridBottom = this.rulerSize + this.height * this.cellSize;

        // 横线
        ctx.beginPath();
        ctx.moveTo(gridLeft, centerY);
        ctx.lineTo(gridRight, centerY);
        ctx.stroke();

        // 竖线
        ctx.beginPath();
        ctx.moveTo(centerX, gridTop);
        ctx.lineTo(centerX, gridBottom);
        ctx.stroke();
    }

    clearOverlay() {
        if (this.overlayCtx && this.overlayCanvas) {
            this.overlayCtx.clearRect(0, 0, this.overlayCanvas.width, this.overlayCanvas.height);
        }
    }

    // 更新“上一个选中格子”显示
    updateLastSelected(x, y) {
        const el = document.getElementById('lastSelectedCell');
        if (el) {
            el.textContent = `x: ${x}, y: ${y}`;
        }
    }
    
    // 自动保存
    autoSave() {
        if (!this.currentProject) return;
        
        const projectData = {
            ...this.currentProject,
            gridData: this.gridData,
            modified: new Date().toISOString()
        };
        
        localStorage.setItem('crossStitchAutoSave', JSON.stringify(projectData));
    }
    
    // 加载自动保存的数据
    loadAutoSave() {
        const saved = localStorage.getItem('crossStitchAutoSave');
        if (saved) {
            try {
                const projectData = JSON.parse(saved);
                this.currentProject = projectData;
                this.width = projectData.width || 28;
                this.height = projectData.height || 38;
                this.gridData = projectData.gridData || {};
                return true;
            } catch (error) {
                console.error('自动保存数据损坏');
            }
        }
        return false;
    }
}

// 全局实例
let tracker = null;

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', () => {
    tracker = new CrossStitchTracker();
    // 首页自动识别 localStorage 缓存并加载
    try {
        if (tracker.loadAutoSave && tracker.loadAutoSave()) {
            tracker.showWorkPage();
        }
    } catch (e) {
        console.warn('自动加载缓存失败:', e);
    }
    
    // 添加点击效果的CSS动画
    const style = document.createElement('style');
    style.textContent = `
        @keyframes clickEffect {
            0% {
                transform: translate(-50%, -50%) scale(0);
                opacity: 1;
            }
            100% {
                transform: translate(-50%, -50%) scale(2);
                opacity: 0;
            }
        }
    `;
    document.head.appendChild(style);
});

// 全局函数（供HTML调用）
function showHomePage() {
    tracker.showHomePage();
}

function showConfigPage() {
    tracker.showConfigPage();
}

function createProject() {
    tracker.createProject();
}

function saveProject() {
    tracker.saveProject();
}

function loadProject() {
    tracker.loadProject();
}

function handleFileLoad(event) {
    tracker.handleFileLoad(event);
}

function clearGrid() {
    tracker.clearGrid();
}

function randomPoint() {
    tracker.randomPoint();
}