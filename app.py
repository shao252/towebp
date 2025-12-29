import flet as ft
from converter import convert_to_webp
import os

def main(page: ft.Page):
    # --- 1. 页面基础设置 ---
    page.title = "ToWebP - 图片转 WebP 工具"
    page.window_width = 600
    page.window_height = 500
    page.theme_mode = ft.ThemeMode.LIGHT # 可以试着改成 DARK 看看效果
    page.padding = 30

    # 存放当前选中的所有文件对象 (ft.FilePickerResultEvent.files)
    selected_files = []

    # --- 2. 控件 (UI元素) ---

    # 标题
    header_text = ft.Text(
        "图片格式转换器",
        size=30,
        weight=ft.FontWeight.BOLD
    )

    # 质量控制滑动条
    quality_slider = ft.Slider(
        min=1,
        max=100,
        divisions=100,
        value=80,
        label="质量: {value}%",
    )

    quality_info = ft.Text("转换质量 (默认80):", size=14, weight=ft.FontWeight.W_500)

    # 用来显示状态的文本
    status_text = ft.Text("请先选择图片...", color=ft.Colors.GREY_700)

    # 结果展示区（可以把转换结果打印在这里）
    result_view = ft.ListView(
        expand=True,
        spacing=10,
        padding=10,
        auto_scroll=True
    )

    # --- 3. 逻辑函数 (交互) ---

    # 当文件选择器有了结果（用户选完图点确定）
    def on_file_picked(e: ft.FilePickerResultEvent):
        if e.files:
            # 清空之前的列表
            selected_files.clear()
            # 把新选的加进去
            selected_files.extend(e.files)
            # 更新界面文字
            status_text.value = f"已就绪: 选中了 {len(selected_files)} 张图片"
            # 启用“开始转换”按钮
            btn_convert.disabled = False
        else:
            status_text.value = "取消了选择"

        page.update()

    # 初始化文件选择器（这是一个不可见的控件，必须先加到 page.overlay 里）
    file_picker = ft.FilePicker(on_result=on_file_picked)
    page.overlay.append(file_picker)

    # 点击“开始转换”按钮的逻辑
    def on_click_convert(e):
        if not selected_files:
            return

        # 1. 锁住按钮防止重复点击
        btn_convert.disabled = True
        status_text.value = "正在转换中，请稍候..."
        # 清空之前的结果列表
        result_view.controls.clear()
        page.update()

            # 2. 遍历所有选中的文件，调用你的 converter.py
        target_q = int(quality_slider.value) # 获取滑动条当前的数值
            
        for f in selected_files:
            file_path = f.path

            # 调用后端函数，并传入质量参数
            success, msg = convert_to_webp(file_path, target_quality=target_q) 

            # 3. 把结果显示在界面上
            if success:     
                icon = ft.Icon(ft.Icons.CHECK_CIRCLE, color=ft.Colors.GREEN)
                text = ft.Text(f"成功: {os.path.basename(msg)}")
            else:
                icon = ft.Icon(ft.Icons.ERROR, color=ft.Colors.RED)
                text = ft.Text(f"失败: {msg}")

        # 加一行到结果列表里
        result_view.controls.append(ft.Row([icon, text]))
        page.update()

        # 4. 全部搞定，恢复状态
        status_text.value = "所有任务处理完成！"
        btn_convert.disabled = False
        page.update()

    # --- 4. 按钮定义 ---

    btn_pick = ft.ElevatedButton(
        "选择图片",
        icon=ft.Icons.FOLDER_OPEN,
        on_click=lambda _: file_picker.pick_files(
            allow_multiple=True,
            file_type=ft.FilePickerFileType.IMAGE
        )
    )

    btn_convert = ft.ElevatedButton(
        "开始转换",
        icon=ft.Icons.PLAY_ARROW,
        on_click=on_click_convert,
        disabled=True # 默认灰色，选了图才亮
    )

    # --- 5. 组装页面布局 ---
    page.add(
        ft.Column(
            [
                ft.Row([header_text], alignment=ft.MainAxisAlignment.CENTER),
                ft.Divider(),
                ft.Row([btn_pick, btn_convert], alignment=ft.MainAxisAlignment.CENTER),
                ft.Column([
                    ft.Row([quality_info], alignment=ft.MainAxisAlignment.CENTER),
                    quality_slider
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0),
                ft.Row([status_text], alignment=ft.MainAxisAlignment.CENTER),
                ft.Divider(),
                ft.Text("转换日志:", weight=ft.FontWeight.BOLD),
                result_view # 这个列表会自动占据剩余空间
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True # 让 Column 撑满整个窗口
        )
    )

ft.app(target=main)
