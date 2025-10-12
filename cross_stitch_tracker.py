import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
import random
from datetime import datetime

class CrossStitchTracker:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("十字绣完成度统计软件")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f8f9fa')
        
        # 设置窗口图标和样式
        self.root.resizable(True, True)
        self.root.minsize(800, 600)
        
        # 现代化配色方案
        self.colors = {
            'primary': '#4a90e2',
            'secondary': '#7ed321', 
            'accent': '#f5a623',
            'background': '#f8f9fa',
            'surface': '#ffffff',
            'text_primary': '#2c3e50',
            'text_secondary': '#7f8c8d',
            'border': '#e1e8ed',
            'success': '#27ae60',
            'warning': '#f39c12',
            'danger': '#e74c3c',
            'completed': '#2ecc71',
            'partial': '#3498db',
            'grid_line': '#ddd'
        }
        
        # 数据存储
        self.data_dir = "cross_stitch_data"
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
        
        # 当前项目数据
        self.current_project = None
        self.grid_data = {}  # 存储格子状态 {(x,y): status} status: 0=未完成, 1=已完成, 2=部分完成
        self.width = 28
        self.height = 38
        
        # 界面状态
        self.current_page = None
        
        # 创建主容器
        self.main_frame = tk.Frame(self.root, bg=self.colors['background'])
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 显示首页
        self.show_home_page()
        
    def clear_frame(self):
        """清空主容器"""
        for widget in self.main_frame.winfo_children():
            widget.destroy()
    
    def show_home_page(self):
        """显示首页"""
        self.current_page = "home"
        self.clear_frame()
        
        # 创建主容器
        container = tk.Frame(self.main_frame, bg=self.colors['background'])
        container.pack(expand=True, fill=tk.BOTH)
        
        # 标题区域
        title_frame = tk.Frame(container, bg=self.colors['background'])
        title_frame.pack(pady=(80, 40))
        
        # 主标题
        title_label = tk.Label(
            title_frame, 
            text="十字绣完成度统计软件", 
            font=("微软雅黑", 32, "bold"),
            bg=self.colors['background'],
            fg=self.colors['text_primary']
        )
        title_label.pack()
        
        # 副标题
        subtitle_label = tk.Label(
            title_frame,
            text="轻松跟踪您的十字绣进度",
            font=("微软雅黑", 14),
            bg=self.colors['background'],
            fg=self.colors['text_secondary']
        )
        subtitle_label.pack(pady=(10, 0))
        
        # 按钮容器
        button_frame = tk.Frame(container, bg=self.colors['background'])
        button_frame.pack(pady=50)
        
        # 新的十字绣按钮
        new_button = tk.Button(
            button_frame,
            text="✨ 新的十字绣",
            font=("微软雅黑", 16, "bold"),
            bg=self.colors['primary'],
            fg='white',
            width=18,
            height=3,
            relief=tk.FLAT,
            cursor='hand2',
            command=self.show_config_page,
            bd=0,
            activebackground='#357abd',
            activeforeground='white'
        )
        new_button.pack(pady=15)
        
        # 加载按钮
        load_button = tk.Button(
            button_frame,
            text="📁 加载项目",
            font=("微软雅黑", 16, "bold"),
            bg=self.colors['success'],
            fg='white',
            width=18,
            height=3,
            relief=tk.FLAT,
            cursor='hand2',
            command=self.load_project,
            bd=0,
            activebackground='#229954',
            activeforeground='white'
        )
        load_button.pack(pady=15)
        
        # 添加现代化悬停效果
        self.add_modern_hover_effect(new_button, '#357abd', self.colors['primary'])
        self.add_modern_hover_effect(load_button, '#229954', self.colors['success'])
        
        # 底部信息
        info_frame = tk.Frame(container, bg=self.colors['background'])
        info_frame.pack(side=tk.BOTTOM, pady=30)
        
        info_label = tk.Label(
            info_frame,
            text="支持自定义尺寸 • 自动保存 • 实时统计",
            font=("微软雅黑", 12),
            bg=self.colors['background'],
            fg=self.colors['text_secondary']
        )
        info_label.pack()
    
    def add_hover_effect(self, button, hover_color, normal_color):
        """添加按钮悬停效果"""
        def on_enter(e):
            button.configure(bg=hover_color)
        
        def on_leave(e):
            button.configure(bg=normal_color)
        
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)
    
    def add_modern_hover_effect(self, button, hover_color, normal_color):
        """添加现代化按钮悬停效果"""
        def on_enter(e):
            button.configure(bg=hover_color)
            # 添加轻微的阴影效果
            button.configure(relief=tk.RAISED, bd=2)
        
        def on_leave(e):
            button.configure(bg=normal_color)
            button.configure(relief=tk.FLAT, bd=0)
        
        def on_click(e):
            button.configure(relief=tk.SUNKEN, bd=2)
            button.after(100, lambda: button.configure(relief=tk.FLAT, bd=0))
        
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)
        button.bind("<Button-1>", on_click)
    
    def show_config_page(self):
        """显示配置页面"""
        self.current_page = "config"
        self.clear_frame()
        
        # 创建主容器
        container = tk.Frame(self.main_frame, bg=self.colors['background'])
        container.pack(expand=True, fill=tk.BOTH)
        
        # 标题区域
        title_frame = tk.Frame(container, bg=self.colors['background'])
        title_frame.pack(pady=(60, 40))
        
        title_label = tk.Label(
            title_frame,
            text="⚙️ 配置十字绣尺寸",
            font=("微软雅黑", 28, "bold"),
            bg=self.colors['background'],
            fg=self.colors['text_primary']
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="设置您的十字绣项目尺寸（1-100格）",
            font=("微软雅黑", 14),
            bg=self.colors['background'],
            fg=self.colors['text_secondary']
        )
        subtitle_label.pack(pady=(10, 0))
        
        # 配置卡片
        config_card = tk.Frame(container, bg=self.colors['surface'], relief=tk.FLAT, bd=0)
        config_card.pack(pady=40, padx=100, fill=tk.X)
        
        # 添加卡片阴影效果
        shadow_frame = tk.Frame(container, bg='#e0e0e0', height=2)
        shadow_frame.pack(fill=tk.X, padx=102)
        
        # 配置内容
        config_content = tk.Frame(config_card, bg=self.colors['surface'])
        config_content.pack(pady=40, padx=40)
        
        # 横轴配置
        width_section = tk.Frame(config_content, bg=self.colors['surface'])
        width_section.pack(pady=20, fill=tk.X)
        
        width_label = tk.Label(
            width_section,
            text="横轴格子数量",
            font=("微软雅黑", 16, "bold"),
            bg=self.colors['surface'],
            fg=self.colors['text_primary']
        )
        width_label.pack(anchor=tk.W)
        
        width_desc = tk.Label(
            width_section,
            text="设置十字绣的宽度",
            font=("微软雅黑", 12),
            bg=self.colors['surface'],
            fg=self.colors['text_secondary']
        )
        width_desc.pack(anchor=tk.W, pady=(5, 10))
        
        self.width_var = tk.StringVar(value="28")
        width_spinbox = tk.Spinbox(
            width_section,
            from_=1,
            to=100,
            textvariable=self.width_var,
            font=("微软雅黑", 14),
            width=15,
            relief=tk.FLAT,
            bd=2,
            highlightthickness=1,
            highlightcolor=self.colors['primary']
        )
        width_spinbox.pack(anchor=tk.W)
        
        # 分隔线
        separator1 = tk.Frame(config_content, bg=self.colors['border'], height=1)
        separator1.pack(fill=tk.X, pady=20)
        
        # 纵轴配置
        height_section = tk.Frame(config_content, bg=self.colors['surface'])
        height_section.pack(pady=20, fill=tk.X)
        
        height_label = tk.Label(
            height_section,
            text="纵轴格子数量",
            font=("微软雅黑", 16, "bold"),
            bg=self.colors['surface'],
            fg=self.colors['text_primary']
        )
        height_label.pack(anchor=tk.W)
        
        height_desc = tk.Label(
            height_section,
            text="设置十字绣的高度",
            font=("微软雅黑", 12),
            bg=self.colors['surface'],
            fg=self.colors['text_secondary']
        )
        height_desc.pack(anchor=tk.W, pady=(5, 10))
        
        self.height_var = tk.StringVar(value="38")
        height_spinbox = tk.Spinbox(
            height_section,
            from_=1,
            to=100,
            textvariable=self.height_var,
            font=("微软雅黑", 14),
            width=15,
            relief=tk.FLAT,
            bd=2,
            highlightthickness=1,
            highlightcolor=self.colors['primary']
        )
        height_spinbox.pack(anchor=tk.W)
        
        # 按钮容器
        button_frame = tk.Frame(container, bg=self.colors['background'])
        button_frame.pack(pady=40)
        
        # 确定按钮
        confirm_button = tk.Button(
            button_frame,
            text="✅ 创建项目",
            font=("微软雅黑", 14, "bold"),
            bg=self.colors['primary'],
            fg='white',
            width=15,
            height=2,
            relief=tk.FLAT,
            cursor='hand2',
            command=self.create_new_project,
            bd=0,
            activebackground='#357abd',
            activeforeground='white'
        )
        confirm_button.pack(side=tk.LEFT, padx=15)
        
        # 返回按钮
        back_button = tk.Button(
            button_frame,
            text="🔙 返回",
            font=("微软雅黑", 14, "bold"),
            bg=self.colors['text_secondary'],
            fg='white',
            width=15,
            height=2,
            relief=tk.FLAT,
            cursor='hand2',
            command=self.show_home_page,
            bd=0,
            activebackground='#6c7b7d',
            activeforeground='white'
        )
        back_button.pack(side=tk.LEFT, padx=15)
        
        # 添加现代化悬停效果
        self.add_modern_hover_effect(confirm_button, '#357abd', self.colors['primary'])
        self.add_modern_hover_effect(back_button, '#6c7b7d', self.colors['text_secondary'])
    
    def create_new_project(self):
        """创建新项目"""
        try:
            width = int(self.width_var.get())
            height = int(self.height_var.get())
            
            if not (1 <= width <= 100) or not (1 <= height <= 100):
                messagebox.showerror("错误", "尺寸必须在1-100之间")
                return
            
            self.width = width
            self.height = height
            self.grid_data = {}
            
            # 生成项目名称
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            self.current_project = f"project_{timestamp}.json"
            
            self.show_cross_stitch_page()
            
        except ValueError:
            messagebox.showerror("错误", "请输入有效的数字")
    
    def load_project(self):
        """加载项目"""
        file_path = filedialog.askopenfilename(
            title="选择项目文件",
            initialdir=self.data_dir,
            filetypes=[("JSON files", "*.json")]
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                self.width = data['width']
                self.height = data['height']
                self.grid_data = {tuple(map(int, k.split(','))): v for k, v in data['grid_data'].items()}
                self.current_project = os.path.basename(file_path)
                
                self.show_cross_stitch_page()
                
            except Exception as e:
                messagebox.showerror("错误", f"加载项目失败: {str(e)}")
    
    def show_cross_stitch_page(self):
        """显示十字绣主界面"""
        self.current_page = "cross_stitch"
        self.clear_frame()
        
        # 顶部统计栏
        self.create_stats_bar()
        
        # 主要内容区域
        content_frame = tk.Frame(self.main_frame, bg='#f0f0f0')
        content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # 创建画布和滚动条
        self.create_canvas_with_scrollbars(content_frame)
        
        # 底部按钮栏
        self.create_button_bar()
        
        # 绘制网格
        self.draw_grid()
        
        # 自动保存
        self.auto_save()
    
    def create_stats_bar(self):
        """创建统计栏"""
        stats_frame = tk.Frame(self.main_frame, bg=self.colors['surface'], height=100, relief=tk.FLAT, bd=0)
        stats_frame.pack(fill=tk.X, padx=0, pady=0)
        stats_frame.pack_propagate(False)
        
        # 添加统计栏阴影
        shadow_frame = tk.Frame(self.main_frame, bg='#e0e0e0', height=2)
        shadow_frame.pack(fill=tk.X)
        
        # 统计容器
        stats_container = tk.Frame(stats_frame, bg=self.colors['surface'])
        stats_container.pack(expand=True, fill=tk.BOTH, padx=30, pady=20)
        
        # 左侧统计信息
        stats_left = tk.Frame(stats_container, bg=self.colors['surface'])
        stats_left.pack(side=tk.LEFT, fill=tk.Y)
        
        # 计算统计数据
        total_cells = self.grid_width * self.grid_height
        completed_cells = sum(sum(row) for row in self.grid_data)
        completion_rate = (completed_cells / total_cells * 100) if total_cells > 0 else 0
        
        # 总格子数卡片
        self.total_card = tk.Frame(stats_left, bg='#f8f9fa', relief=tk.FLAT, bd=0)
        self.total_card.pack(side=tk.LEFT, padx=(0, 20), pady=10, fill=tk.Y)
        
        total_icon = tk.Label(
            self.total_card,
            text="📊",
            font=("微软雅黑", 16),
            bg='#f8f9fa',
            fg=self.colors['text_primary']
        )
        total_icon.pack(pady=(10, 5))
        
        self.total_label = tk.Label(
            self.total_card,
            text=f"{total_cells}",
            font=("微软雅黑", 18, "bold"),
            bg='#f8f9fa',
            fg=self.colors['text_primary']
        )
        self.total_label.pack()
        
        total_desc = tk.Label(
            self.total_card,
            text="总格子",
            font=("微软雅黑", 10),
            bg='#f8f9fa',
            fg=self.colors['text_secondary']
        )
        total_desc.pack(pady=(0, 10), padx=15)
        
        # 已完成卡片
        self.completed_card = tk.Frame(stats_left, bg='#e8f5e8', relief=tk.FLAT, bd=0)
        self.completed_card.pack(side=tk.LEFT, padx=(0, 20), pady=10, fill=tk.Y)
        
        completed_icon = tk.Label(
            self.completed_card,
            text="✅",
            font=("微软雅黑", 16),
            bg='#e8f5e8',
            fg='#27ae60'
        )
        completed_icon.pack(pady=(10, 5))
        
        self.completed_label = tk.Label(
            self.completed_card,
            text=f"{completed_cells}",
            font=("微软雅黑", 18, "bold"),
            bg='#e8f5e8',
            fg='#27ae60'
        )
        self.completed_label.pack()
        
        completed_desc = tk.Label(
            self.completed_card,
            text="已完成",
            font=("微软雅黑", 10),
            bg='#e8f5e8',
            fg='#27ae60'
        )
        completed_desc.pack(pady=(0, 10), padx=15)
        
        # 完成率卡片
        self.rate_card = tk.Frame(stats_left, bg='#e3f2fd', relief=tk.FLAT, bd=0)
        self.rate_card.pack(side=tk.LEFT, padx=(0, 20), pady=10, fill=tk.Y)
        
        rate_icon = tk.Label(
            self.rate_card,
            text="📈",
            font=("微软雅黑", 16),
            bg='#e3f2fd',
            fg=self.colors['primary']
        )
        rate_icon.pack(pady=(10, 5))
        
        self.rate_label = tk.Label(
            self.rate_card,
            text=f"{completion_rate:.1f}%",
            font=("微软雅黑", 18, "bold"),
            bg='#e3f2fd',
            fg=self.colors['primary']
        )
        self.rate_label.pack()
        
        rate_desc = tk.Label(
            self.rate_card,
            text="完成率",
            font=("微软雅黑", 10),
            bg='#e3f2fd',
            fg=self.colors['primary']
        )
        rate_desc.pack(pady=(0, 10), padx=15)
        
        # 右侧按钮区域
        button_area = tk.Frame(stats_container, bg=self.colors['surface'])
        button_area.pack(side=tk.RIGHT, fill=tk.Y)
        
        # 返回按钮
        back_button = tk.Button(
            button_area,
            text="🏠 返回首页",
            font=("微软雅黑", 12, "bold"),
            bg='#ff6b6b',
            fg='white',
            relief=tk.FLAT,
            cursor='hand2',
            command=self.show_home_page,
            width=12,
            height=2,
            bd=0,
            activebackground='#ff5252',
            activeforeground='white'
        )
        back_button.pack(pady=20)
        
        # 添加悬停效果
        self.add_modern_hover_effect(back_button, '#ff5252', '#ff6b6b')
    
    def create_canvas_with_scrollbars(self, parent):
        """创建带滚动条的画布"""
        # 创建画布容器
        canvas_frame = tk.Frame(parent, bg='#f0f0f0')
        canvas_frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建画布
        self.canvas = tk.Canvas(
            canvas_frame,
            bg='white',
            scrollregion=(0, 0, 0, 0)
        )
        
        # 创建滚动条
        v_scrollbar = tk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        h_scrollbar = tk.Scrollbar(canvas_frame, orient=tk.HORIZONTAL, command=self.canvas.xview)
        
        self.canvas.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # 布局
        self.canvas.grid(row=0, column=0, sticky="nsew")
        v_scrollbar.grid(row=0, column=1, sticky="ns")
        h_scrollbar.grid(row=1, column=0, sticky="ew")
        
        canvas_frame.grid_rowconfigure(0, weight=1)
        canvas_frame.grid_columnconfigure(0, weight=1)
        
        # 绑定事件
        self.canvas.bind("<Button-1>", self.on_left_click)
        self.canvas.bind("<Button-3>", self.on_right_click)
        self.canvas.bind("<Motion>", self.on_mouse_motion)
    
    def create_button_bar(self):
        """创建底部按钮栏"""
        # 顶部分隔线
        separator = tk.Frame(self.main_frame, bg='#e0e0e0', height=2)
        separator.pack(fill=tk.X)
        
        button_frame = tk.Frame(self.main_frame, bg=self.colors['surface'], height=80)
        button_frame.pack(fill=tk.X, padx=0, pady=0)
        button_frame.pack_propagate(False)
        
        # 按钮容器
        button_container = tk.Frame(button_frame, bg=self.colors['surface'])
        button_container.pack(expand=True, fill=tk.BOTH, padx=30, pady=15)
        
        # 左侧按钮组
        left_buttons = tk.Frame(button_container, bg=self.colors['surface'])
        left_buttons.pack(side=tk.LEFT)
        
        # 保存按钮
        save_button = tk.Button(
            left_buttons,
            text="💾 保存项目",
            font=("微软雅黑", 12, "bold"),
            bg='#27ae60',
            fg='white',
            width=12,
            height=2,
            relief=tk.FLAT,
            cursor='hand2',
            command=self.save_project,
            bd=0,
            activebackground='#229954',
            activeforeground='white'
        )
        save_button.pack(side=tk.LEFT, padx=(0, 15))
        
        # 清空按钮
        clear_button = tk.Button(
            left_buttons,
            text="🗑️ 清空网格",
            font=("微软雅黑", 12, "bold"),
            bg='#f39c12',
            fg='white',
            width=12,
            height=2,
            relief=tk.FLAT,
            cursor='hand2',
            command=self.clear_grid,
            bd=0,
            activebackground='#e67e22',
            activeforeground='white'
        )
        clear_button.pack(side=tk.LEFT, padx=(0, 15))
        
        # 随机按钮
        random_button = tk.Button(
            left_buttons,
            text="🎲 随机填充",
            font=("微软雅黑", 12, "bold"),
            bg='#9b59b6',
            fg='white',
            width=12,
            height=2,
            relief=tk.FLAT,
            cursor='hand2',
            command=self.create_random_project,
            bd=0,
            activebackground='#8e44ad',
            activeforeground='white'
        )
        random_button.pack(side=tk.LEFT, padx=(0, 15))
        
        # 右侧信息区域
        info_area = tk.Frame(button_container, bg=self.colors['surface'])
        info_area.pack(side=tk.RIGHT, fill=tk.Y)
        
        # 操作提示
        tip_label = tk.Label(
            info_area,
            text="💡 左键：完成 | 右键：部分完成 | 再次点击：取消",
            font=("微软雅黑", 10),
            bg=self.colors['surface'],
            fg=self.colors['text_secondary']
        )
        tip_label.pack(pady=10)
        
        # 添加现代化悬停效果
        self.add_modern_hover_effect(save_button, '#229954', '#27ae60')
        self.add_modern_hover_effect(clear_button, '#e67e22', '#f39c12')
        self.add_modern_hover_effect(random_button, '#8e44ad', '#9b59b6')
    
    def draw_grid(self):
        """绘制网格"""
        self.canvas.delete("all")
        
        cell_size = 22  # 稍微增大格子尺寸
        ruler_size = 40  # 增大标尺区域
        
        # 计算总尺寸
        total_width = self.width * cell_size + ruler_size
        total_height = self.height * cell_size + ruler_size
        
        # 设置滚动区域
        self.canvas.configure(scrollregion=(0, 0, total_width, total_height))
        
        # 绘制标尺背景
        self.canvas.create_rectangle(0, 0, ruler_size, total_height, fill='#f8f9fa', outline='')
        self.canvas.create_rectangle(0, 0, total_width, ruler_size, fill='#f8f9fa', outline='')
        
        # 绘制Y轴标尺
        for i in range(self.height + 1):
            y = ruler_size + i * cell_size
            if i % 5 == 0:
                # 主要刻度线
                self.canvas.create_line(0, y, ruler_size, y, fill=self.colors['primary'], width=2)
                if i > 0:
                    # 数字标签
                    self.canvas.create_text(20, y - cell_size//2, text=str(i), 
                                          font=("微软雅黑", 10, "bold"), fill=self.colors['text_primary'])
            elif i % 1 == 0:
                # 次要刻度线
                self.canvas.create_line(ruler_size-15, y, ruler_size, y, fill=self.colors['border'], width=1)
        
        # 绘制X轴标尺
        for i in range(self.width + 1):
            x = ruler_size + i * cell_size
            if i % 5 == 0:
                # 主要刻度线
                self.canvas.create_line(x, 0, x, ruler_size, fill=self.colors['primary'], width=2)
                if i > 0:
                    # 数字标签
                    self.canvas.create_text(x - cell_size//2, 20, text=str(i), 
                                          font=("微软雅黑", 10, "bold"), fill=self.colors['text_primary'])
            elif i % 1 == 0:
                # 次要刻度线
                self.canvas.create_line(x, ruler_size-15, x, ruler_size, fill=self.colors['border'], width=1)
        
        # 绘制网格和格子
        for y in range(self.height):
            for x in range(self.width):
                x1 = ruler_size + x * cell_size
                y1 = ruler_size + y * cell_size
                x2 = x1 + cell_size
                y2 = y1 + cell_size
                
                # 获取格子状态
                status = self.grid_data.get((x, y), 0)
                
                # 设置颜色和样式
                if status == 1:  # 已完成
                    fill_color = '#27ae60'
                    outline_color = '#229954'
                    outline_width = 2
                elif status == 2:  # 部分完成
                    fill_color = self.colors['primary']
                    outline_color = '#357abd'
                    outline_width = 2
                else:  # 未完成
                    fill_color = '#ffffff'
                    outline_color = '#e1e8ed'
                    outline_width = 1
                
                # 绘制格子
                rect_id = self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=fill_color,
                    outline=outline_color,
                    width=outline_width,
                    tags=f"cell_{x}_{y}"
                )
                
                # 为已完成的格子添加勾选标记
                if status == 1:
                    center_x = x1 + cell_size // 2
                    center_y = y1 + cell_size // 2
                    self.canvas.create_text(center_x, center_y, text="✓", 
                                          font=("微软雅黑", 12, "bold"), fill='white')
                elif status == 2:
                    center_x = x1 + cell_size // 2
                    center_y = y1 + cell_size // 2
                    self.canvas.create_text(center_x, center_y, text="◐", 
                                          font=("微软雅黑", 10, "bold"), fill='white')
                
                # 为每5行/列添加更粗的边框
                if x % 5 == 0:
                    self.canvas.create_line(x1, y1, x1, y2, fill=self.colors['primary'], width=2)
                if y % 5 == 0:
                    self.canvas.create_line(x1, y1, x2, y1, fill=self.colors['primary'], width=2)
    
    def get_cell_from_coords(self, x, y):
        """根据坐标获取格子位置"""
        cell_size = 22  # 与draw_grid中的尺寸保持一致
        ruler_size = 40  # 与draw_grid中的尺寸保持一致
        
        if x < ruler_size or y < ruler_size:
            return None
        
        cell_x = (x - ruler_size) // cell_size
        cell_y = (y - ruler_size) // cell_size
        
        if 0 <= cell_x < self.width and 0 <= cell_y < self.height:
            return (cell_x, cell_y)
        return None
    
    def on_left_click(self, event):
        """左键点击事件"""
        x = self.canvas.canvasx(event.x)
        y = self.canvas.canvasy(event.y)
        cell = self.get_cell_from_coords(x, y)
        
        if cell:
            cell_x, cell_y = cell
            # 切换状态：未完成 -> 已完成 -> 未完成
            current_status = self.grid_data.get((cell_x, cell_y), 0)
            new_status = 1 if current_status != 1 else 0
            self.grid_data[(cell_x, cell_y)] = new_status
            
            self.update_cell_display(cell_x, cell_y)
            self.update_stats()
            self.add_click_effect(x, y, '#2ecc71')
    
    def on_right_click(self, event):
        """右键点击事件"""
        x = self.canvas.canvasx(event.x)
        y = self.canvas.canvasy(event.y)
        cell = self.get_cell_from_coords(x, y)
        
        if cell:
            cell_x, cell_y = cell
            # 切换状态：未完成 -> 部分完成 -> 未完成
            current_status = self.grid_data.get((cell_x, cell_y), 0)
            new_status = 2 if current_status != 2 else 0
            self.grid_data[(cell_x, cell_y)] = new_status
            
            self.update_cell_display(cell_x, cell_y)
            self.update_stats()
            self.add_click_effect(x, y, '#3498db')
    
    def on_mouse_motion(self, event):
        """鼠标移动事件"""
        x = self.canvas.canvasx(event.x)
        y = self.canvas.canvasy(event.y)
        cell = self.get_cell_from_coords(x, y)
        
        if cell:
            self.canvas.configure(cursor='hand2')
        else:
            self.canvas.configure(cursor='')
    
    def update_cell_display(self, cell_x, cell_y):
        """更新单个格子显示"""
        cell_size = 20
        ruler_size = 30
        
        x1 = ruler_size + cell_x * cell_size
        y1 = ruler_size + cell_y * cell_size
        x2 = x1 + cell_size
        y2 = y1 + cell_size
        
        # 获取格子状态
        status = self.grid_data.get((cell_x, cell_y), 0)
        
        # 设置颜色
        if status == 1:  # 已完成
            fill_color = '#2ecc71'
        elif status == 2:  # 部分完成
            fill_color = '#3498db'
        else:  # 未完成
            fill_color = 'white'
        
        # 删除旧的格子
        self.canvas.delete(f"cell_{cell_x}_{cell_y}")
        
        # 绘制新的格子
        self.canvas.create_rectangle(
            x1, y1, x2, y2,
            fill=fill_color,
            outline='#bdc3c7',
            width=1,
            tags=f"cell_{cell_x}_{cell_y}"
        )
    
    def add_click_effect(self, x, y, color):
        """添加点击特效"""
        # 创建圆形特效
        effect_id = self.canvas.create_oval(
            x-10, y-10, x+10, y+10,
            fill=color,
            outline=color,
            width=2
        )
        
        # 动画效果
        def animate(size):
            if size > 30:
                self.canvas.delete(effect_id)
                return
            
            self.canvas.coords(effect_id, x-size, y-size, x+size, y+size)
            self.canvas.itemconfig(effect_id, outline=color, width=max(1, 3-size//10))
            self.root.after(50, lambda: animate(size + 5))
        
        animate(10)
    
    def update_stats(self):
        """更新统计信息"""
        total_cells = self.width * self.height
        completed_cells = sum(1 for status in self.grid_data.values() if status == 1)
        partial_cells = sum(1 for status in self.grid_data.values() if status == 2)
        
        completion_rate = (completed_cells / total_cells * 100) if total_cells > 0 else 0
        
        # 更新卡片中的标签
        if hasattr(self, 'total_label'):
            self.total_label.configure(text=f"{total_cells}")
        if hasattr(self, 'completed_label'):
            self.completed_label.configure(text=f"{completed_cells}")
        if hasattr(self, 'rate_label'):
            self.rate_label.configure(text=f"{completion_rate:.1f}%")
    
    def save_project(self):
        """保存项目"""
        if not self.current_project:
            return
        
        try:
            data = {
                'width': self.width,
                'height': self.height,
                'grid_data': {f"{k[0]},{k[1]}": v for k, v in self.grid_data.items()},
                'last_saved': datetime.now().isoformat()
            }
            
            file_path = os.path.join(self.data_dir, self.current_project)
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            messagebox.showinfo("成功", "项目已保存")
            
        except Exception as e:
            messagebox.showerror("错误", f"保存失败: {str(e)}")
    
    def auto_save(self):
        """自动保存"""
        if self.current_project and self.current_page == "cross_stitch":
            try:
                data = {
                    'width': self.width,
                    'height': self.height,
                    'grid_data': {f"{k[0]},{k[1]}": v for k, v in self.grid_data.items()},
                    'last_saved': datetime.now().isoformat()
                }
                
                file_path = os.path.join(self.data_dir, self.current_project)
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                    
            except Exception:
                pass  # 静默失败
        
        # 每30秒自动保存一次
        self.root.after(30000, self.auto_save)
    
    def clear_grid(self):
        """清空网格"""
        result = messagebox.askyesno("确认", "确定要清空所有网格吗？此操作不可撤销。")
        if result:
            self.grid_data = {}
            self.draw_grid()
            self.update_stats()
            self.auto_save()
            messagebox.showinfo("提示", "网格已清空！")
    
    def create_random_project(self):
        """创建随机项目"""
        if messagebox.askyesno("确认", "这将创建一个新的28×38随机十字绣项目，当前进度将丢失。是否继续？"):
            self.width = 28
            self.height = 38
            self.grid_data = {}
            
            # 随机生成一些已完成和部分完成的格子
            total_cells = self.width * self.height
            completed_count = random.randint(total_cells // 10, total_cells // 3)
            partial_count = random.randint(total_cells // 20, total_cells // 10)
            
            # 随机选择位置
            all_positions = [(x, y) for x in range(self.width) for y in range(self.height)]
            random.shuffle(all_positions)
            
            # 设置已完成的格子
            for i in range(completed_count):
                self.grid_data[all_positions[i]] = 1
            
            # 设置部分完成的格子
            for i in range(completed_count, completed_count + partial_count):
                self.grid_data[all_positions[i]] = 2
            
            # 生成新的项目名称
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            self.current_project = f"random_project_{timestamp}.json"
            
            # 重新绘制
            self.draw_grid()
            self.update_stats()
    
    def run(self):
        """运行应用程序"""
        self.root.mainloop()

if __name__ == "__main__":
    app = CrossStitchTracker()
    app.run()