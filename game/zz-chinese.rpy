## 简体中文本地化支持文件
## 1) 注册中文语言选项（主菜单旗帜 + 设置菜单语言列表）
## 2) 用中文字体替换原版英文字体，避免缺字方块
## 3) 首次启动默认使用中文

init -998 python:
    try:
        languages.append({"Folder": "chinese", "Name": "简体中文", "Flag": "gui/chinese.png"})
    except Exception:
        pass


init 999 python:

    _cn_fonts = {
        # 原版正文字体 -> 中文字体
        "DejaVuSans.ttf":        ("fonts/cn/NotoSansSC-Regular.otf", "fonts/cn/NotoSansSC-Bold.otf"),
        "DejaVuSans-Bold.ttf":   ("fonts/cn/NotoSansSC-Bold.otf",    "fonts/cn/NotoSansSC-Bold.otf"),
        "times-new-roman.ttf":   ("fonts/cn/NotoSerifSC-Regular.otf", "fonts/cn/NotoSerifSC-Bold.otf"),
        "old-stamper.ttf":       ("fonts/cn/NotoSerifSC-Bold.otf",   "fonts/cn/NotoSerifSC-Bold.otf"),
        "CinzelDecorative-Regular.ttf": ("fonts/cn/NotoSerifSC-Regular.otf", "fonts/cn/NotoSerifSC-Bold.otf"),
        "CinzelDecorative-Bold.ttf":    ("fonts/cn/NotoSerifSC-Bold.otf",    "fonts/cn/NotoSerifSC-Bold.otf"),
        # 手写体 -> 中文手写/卡通体
        "Kalam-Regular.ttf":     ("fonts/cn/ZCOOLKuaiLe-Regular.ttf", "fonts/cn/ZCOOLKuaiLe-Regular.ttf"),
        "Kalam-Bold.ttf":        ("fonts/cn/ZCOOLKuaiLe-Regular.ttf", "fonts/cn/ZCOOLKuaiLe-Regular.ttf"),
        "comic-book-400.otf":    ("fonts/cn/ZCOOLKuaiLe-Regular.ttf", "fonts/cn/ZCOOLKuaiLe-Regular.ttf"),
        "HomemadeApple-Regular.ttf": ("fonts/cn/MaShanZheng-Regular.ttf", "fonts/cn/MaShanZheng-Regular.ttf"),
        # 装饰标题体
        "Firestarter_Z.ttf":     ("fonts/cn/NotoSansSC-Bold.otf",    "fonts/cn/NotoSansSC-Bold.otf"),
    }

    for _cn_name, (_cn_regular, _cn_bold) in _cn_fonts.items():
        for _cn_b in (False, True):
            for _cn_i in (False, True):
                config.font_replacement_map[(_cn_name, _cn_b, _cn_i)] = (
                    _cn_bold if _cn_b else _cn_regular, _cn_b, _cn_i)
        config.font_replacement_map[("fonts/" + _cn_name, False, False)] = (_cn_regular, False, False)
        config.font_replacement_map[("fonts/" + _cn_name, True, False)] = (_cn_bold, True, False)
        config.font_replacement_map[("fonts/" + _cn_name, False, True)] = (_cn_regular, False, True)
        config.font_replacement_map[("fonts/" + _cn_name, True, True)] = (_cn_bold, True, True)


init 999 python:
    # 首次启动时默认切换到简体中文；之后尊重玩家在设置里的选择
    if not persistent.cn_first_run_done:
        persistent.cn_first_run_done = True
        renpy.game.preferences.language = "chinese"
