#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
十字绣追踪器 - HTML版本启动器
自动启动HTTP服务器并在浏览器中打开应用
"""

import os
import sys
import time
import functools
import socket
import threading
import webbrowser
import logging
from flask import Flask, send_from_directory
import traceback
from http.server import HTTPServer, SimpleHTTPRequestHandler
from socketserver import TCPServer
import tkinter as tk
from tkinter import messagebox


class CrossStitchLauncher:
    def __init__(self):
        self.server = None
        self.server_thread = None
        self.port = 8000
        self.host = 'localhost'
        
        # 处理PyInstaller打包后的路径
        if getattr(sys, 'frozen', False):
            # 如果是打包后的exe文件
            self.app_dir = sys._MEIPASS
            # 设置日志文件到用户目录
            log_dir = os.path.expanduser("~")
            log_file = os.path.join(log_dir, "CrossStitchTracker.log")
        else:
            # 开发环境
            self.app_dir = os.path.dirname(os.path.abspath(__file__))
            log_file = os.path.join(self.app_dir, "CrossStitchTracker.log")
        
        # 配置日志
        logging.basicConfig(
            level=logging.DEBUG,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file, encoding='utf-8'),
                logging.StreamHandler(sys.stdout)
            ]
        )
        self.logger = logging.getLogger(__name__)
        self.logger.info(f"日志文件位置: {log_file}")
        self.logger.info(f"应用目录: {self.app_dir}")
        self.logger.info(f"是否为打包版本: {getattr(sys, 'frozen', False)}")
        
    def find_available_port(self, start_port=8000, max_attempts=50):
        """查找可用端口"""
        for port in range(start_port, start_port + max_attempts):
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.bind(('localhost', port))
                    return port
            except OSError:
                continue
        return None
    
    def start_server(self):
        """启动HTTP服务器"""
        try:
            self.logger.info("开始启动HTTP服务器")
            
            # 切换到应用目录
            self.logger.info(f"切换到应用目录: {self.app_dir}")
            os.chdir(self.app_dir)
            self.logger.info(f"当前工作目录已切换到: {os.getcwd()}")
            self.logger.info(f"列出应用目录内容: {os.listdir(self.app_dir)}")
            
            # 查找可用端口
            self.logger.info("查找可用端口")
            self.port = self.find_available_port()
            if self.port is None:
                raise Exception("无法找到可用端口")
            
            self.logger.info(f"找到可用端口: {self.port}")
            
            # 创建Flask应用
            app = Flask(__name__)

            @app.route('/')
            def index():
                return send_from_directory(self.app_dir, 'index.html')

            @app.route('/<path:filename>')
            def serve_static(filename):
                return send_from_directory(self.app_dir, filename)

            self.logger.info("Flask应用创建成功")
            
            print(f"🚀 十字绣追踪器服务器启动中...")
            print(f"📍 地址: http://{self.host}:{self.port}")
            print(f"📁 目录: {self.app_dir}")
            print(f"⏰ 启动时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")
            print("=" * 50)
            
            # 在新线程中启动Flask服务器
            self.logger.info("启动Flask服务器线程")
            self.server_thread = threading.Thread(target=app.run, kwargs={'host': self.host, 'port': self.port, 'debug': False}, daemon=True)
            self.server_thread.start()
            self.logger.info("Flask服务器线程启动成功")
            
            return True
            
        except Exception as e:
            error_msg = f"服务器启动失败: {e}"
            self.logger.error(error_msg)
            self.logger.error(f"错误详情: {traceback.format_exc()}")
            print(f"❌ {error_msg}")
            return False
    
    def open_browser(self):
        """打开浏览器"""
        try:
            url = f"http://{self.host}:{self.port}"
            print(f"🌐 正在打开浏览器: {url}")
            
            # 等待服务器完全启动
            time.sleep(1)
            
            # 尝试打开浏览器
            webbrowser.open(url)
            return True
            
        except Exception as e:
            print(f"❌ 打开浏览器失败: {e}")
            return False
    
    def show_gui(self):
        """显示简单的GUI控制面板"""
        try:
            root = tk.Tk()
            root.title("十字绣追踪器")
            root.geometry("400x300")
            root.resizable(False, False)
            
            # 设置图标（如果有的话）
            try:
                root.iconbitmap(default="icon.ico")
            except:
                pass
            
            # 主框架
            main_frame = tk.Frame(root, padx=20, pady=20)
            main_frame.pack(fill=tk.BOTH, expand=True)
            
            # 标题
            title_label = tk.Label(main_frame, text="🧵 十字绣追踪器", 
                                 font=("Arial", 16, "bold"))
            title_label.pack(pady=(0, 20))
            
            # 状态信息
            status_frame = tk.Frame(main_frame)
            status_frame.pack(fill=tk.X, pady=(0, 20))
            
            tk.Label(status_frame, text="服务器地址:", font=("Arial", 10)).pack(anchor=tk.W)
            url_label = tk.Label(status_frame, text=f"http://{self.host}:{self.port}", 
                               font=("Arial", 10, "bold"), fg="blue")
            url_label.pack(anchor=tk.W)
            
            tk.Label(status_frame, text="状态:", font=("Arial", 10)).pack(anchor=tk.W, pady=(10, 0))
            status_label = tk.Label(status_frame, text="🟢 运行中", 
                                  font=("Arial", 10, "bold"), fg="green")
            status_label.pack(anchor=tk.W)
            
            # 按钮框架
            button_frame = tk.Frame(main_frame)
            button_frame.pack(fill=tk.X, pady=(0, 20))
            
            # 打开浏览器按钮
            open_btn = tk.Button(button_frame, text="🌐 打开浏览器", 
                               command=self.open_browser,
                               font=("Arial", 10), bg="#4CAF50", fg="white",
                               padx=20, pady=5)
            open_btn.pack(side=tk.LEFT, padx=(0, 10))
            
            # 退出按钮
            quit_btn = tk.Button(button_frame, text="❌ 退出", 
                               command=self.quit_application,
                               font=("Arial", 10), bg="#f44336", fg="white",
                               padx=20, pady=5)
            quit_btn.pack(side=tk.RIGHT)
            
            # 说明文本
            info_text = tk.Text(main_frame, height=6, wrap=tk.WORD, 
                              font=("Arial", 9), bg="#f5f5f5")
            info_text.pack(fill=tk.BOTH, expand=True)
            
            info_content = """使用说明:
• 点击"打开浏览器"访问十字绣追踪器
• 在浏览器中创建新项目或加载已有项目
• 左键点击标记完成，右键点击标记部分完成
• 应用会自动保存您的进度
• 关闭此窗口将停止服务器"""
            
            info_text.insert(tk.END, info_content)
            info_text.config(state=tk.DISABLED)
            
            # 设置关闭事件
            root.protocol("WM_DELETE_WINDOW", self.quit_application)
            
            # 启动GUI
            root.mainloop()
            
        except Exception as e:
            print(f"❌ GUI启动失败: {e}")
    
    def quit_application(self):
        """退出应用"""
        try:
            print("\n🛑 正在关闭服务器...")
            if self.server:
                self.server.shutdown()
                self.server.server_close()
            print("✅ 服务器已关闭")
            sys.exit(0)
        except Exception as e:
            print(f"❌ 关闭时出错: {e}")
            sys.exit(1)
    
    def run(self):
        """运行启动器"""
        print("🧵 十字绣追踪器启动器")
        print("=" * 50)
        
        # 显示调试信息
        print(f"🔍 应用目录: {self.app_dir}")
        print(f"🔍 是否为打包版本: {getattr(sys, 'frozen', False)}")
        print(f"🔍 当前工作目录: {os.getcwd()}")
        
        # 列出应用目录中的文件
        try:
            files_in_dir = os.listdir(self.app_dir)
            print(f"🔍 应用目录中的文件: {files_in_dir}")
        except Exception as e:
            print(f"🔍 无法列出应用目录文件: {e}")
        
        # 检查必要文件
        required_files = ['index.html', 'styles.css', 'script.js']
        missing_files = []
        
        for file in required_files:
            file_path = os.path.join(self.app_dir, file)
            if not os.path.exists(file_path):
                missing_files.append(file)
                print(f"❌ 缺少文件: {file_path}")
            else:
                print(f"✅ 找到文件: {file_path}")
        
        if missing_files:
            error_msg = f"❌ 缺少必要文件: {', '.join(missing_files)}"
            print(error_msg)
            try:
                messagebox.showerror("错误", error_msg)
            except:
                pass
            return False
        
        # 启动服务器
        if not self.start_server():
            try:
                messagebox.showerror("错误", "服务器启动失败")
            except:
                pass
            return False
        
        # 打开浏览器
        self.open_browser()
        
        # 显示GUI控制面板
        try:
            self.show_gui()
        except KeyboardInterrupt:
            print("\n🛑 用户中断")
        except Exception as e:
            print(f"❌ 运行时错误: {e}")
        finally:
            self.quit_application()
        
        return True


def main():
    """主函数"""
    launcher = None
    try:
        launcher = CrossStitchLauncher()
        launcher.logger.info("启动器初始化成功")
        launcher.run()
    except Exception as e:
        error_msg = f"启动失败: {e}"
        error_detail = traceback.format_exc()
        
        # 尝试记录到日志
        if launcher and hasattr(launcher, 'logger'):
            launcher.logger.error(error_msg)
            launcher.logger.error(f"错误详情: {error_detail}")
        else:
            # 如果日志系统未初始化，写入临时文件
            try:
                log_file = os.path.join(os.path.expanduser("~"), "CrossStitchTracker_Error.log")
                with open(log_file, 'w', encoding='utf-8') as f:
                    f.write(f"时间: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write(f"错误: {error_msg}\n")
                    f.write(f"详情: {error_detail}\n")
                print(f"错误日志已保存到: {log_file}")
            except:
                pass
        
        print(f"❌ {error_msg}")
        print(f"详细错误信息: {error_detail}")
        
        try:
            messagebox.showerror("启动失败", f"{error_msg}\n\n详细信息请查看日志文件")
        except:
            pass
        sys.exit(1)


if __name__ == "__main__":
    main()