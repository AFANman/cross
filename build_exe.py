#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
十字绣完成度统计软件打包脚本
使用PyInstaller将Python应用程序打包成可执行文件
"""

import os
import sys
import subprocess
import shutil

def check_pyinstaller():
    """检查PyInstaller是否已安装"""
    try:
        import PyInstaller
        print("✓ PyInstaller已安装")
        return True
    except ImportError:
        print("✗ PyInstaller未安装")
        return False

def install_pyinstaller():
    """安装PyInstaller"""
    print("正在安装PyInstaller...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("✓ PyInstaller安装成功")
        return True
    except subprocess.CalledProcessError:
        print("✗ PyInstaller安装失败")
        return False

def create_spec_file():
    """创建PyInstaller规格文件"""
    spec_content = '''# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['launcher.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('index.html', '.'),
        ('styles.css', '.'),
        ('script.js', '.'),
        ('README.md', '.'),
    ],
    hiddenimports=['tkinter', 'webbrowser', 'http.server', 'socketserver'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='十字绣追踪器',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)
'''
    
    with open('cross_stitch_launcher.spec', 'w', encoding='utf-8') as f:
        f.write(spec_content)
    
    print("✓ 规格文件已创建")

def build_executable():
    """构建可执行文件"""
    print("开始构建可执行文件...")
    
    try:
        # 使用规格文件构建
        subprocess.check_call([
            sys.executable, "-m", "PyInstaller",
            "--clean",
            "--noconfirm",
            "cross_stitch_launcher.spec"
        ])
        
        print("✓ 可执行文件构建成功")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"✗ 构建失败: {e}")
        return False

def cleanup():
    """清理临时文件"""
    print("清理临时文件...")
    
    # 删除临时目录
    if os.path.exists('build'):
        shutil.rmtree('build')
        print("✓ 删除build目录")
    
    # 删除规格文件
    if os.path.exists('cross_stitch_launcher.spec'):
        os.remove('cross_stitch_launcher.spec')
        print("✓ 删除规格文件")

def main():
    """主函数"""
    print("=" * 50)
    print("十字绣追踪器 - HTML版本打包脚本")
    print("=" * 50)
    
    # 检查主程序文件是否存在
    if not os.path.exists('launcher.py'):
        print("✗ 找不到主程序文件 launcher.py")
        print("请确保在正确的目录中运行此脚本")
        return False
    
    # 检查HTML文件是否存在
    required_files = ['index.html', 'styles.css', 'script.js']
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"✗ 缺少必要文件: {', '.join(missing_files)}")
        print("请确保所有HTML文件都存在")
        return False
    
    # 检查并安装PyInstaller
    if not check_pyinstaller():
        if not install_pyinstaller():
            print("无法安装PyInstaller，请手动安装：")
            print("pip install pyinstaller")
            return False
    
    # 创建规格文件
    create_spec_file()
    
    # 构建可执行文件
    if not build_executable():
        return False
    
    # 检查输出文件
    exe_path = os.path.join('dist', '十字绣完成度统计软件.exe')
    if os.path.exists(exe_path):
        print(f"✓ 可执行文件已生成: {exe_path}")
        print(f"文件大小: {os.path.getsize(exe_path) / 1024 / 1024:.1f} MB")
    else:
        print("✗ 未找到生成的可执行文件")
        return False
    
    # 清理临时文件
    cleanup()
    
    print("\n" + "=" * 50)
    print("打包完成！")
    print("=" * 50)
    print(f"可执行文件位置: {os.path.abspath(exe_path)}")
    print("您可以双击运行生成的.exe文件")
    print("\n注意事项：")
    print("1. 首次运行可能需要一些时间来解压")
    print("2. 程序会在当前目录创建cross_stitch_data文件夹来保存数据")
    print("3. 如果遇到问题，请检查Windows防火墙和杀毒软件设置")
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        if not success:
            input("\n按Enter键退出...")
            sys.exit(1)
        else:
            input("\n按Enter键退出...")
    except KeyboardInterrupt:
        print("\n\n用户取消操作")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ 发生错误: {e}")
        input("\n按Enter键退出...")
        sys.exit(1)