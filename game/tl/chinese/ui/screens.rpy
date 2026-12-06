# ui/screens.rpy:266
translate chinese 097e5b83:

    # "menu(max = 100,next_str = \"Next\", back_str = \"Back\", back_next_color = \"#FFF\"):"
    "menu(max = 100,next_str = 「Next」, back_str = 「Back」, back_next_color = 「#FFF」):"

# ui/screens.rpy:266
translate chinese 52f248b0:

    # "max <-- How many options are visible at a time If there are more, add \"Next\" button at the end (Takes the last spot) Clicking on Next shows the other options (With Next if there's more after) If no more options, adds \"Back\" button that returns to page 1 next_str/back_str <-- Change the name of the Next/Back button back_next_color <-- Change text color of the Next/Back button"
    "max <-- 一次显示多少个选项 如果还有更多，就在末尾加上「Next」按钮（占用最后一个位置） 点击 Next 会显示其余选项（如果后面还有更多，则继续带 Next） 如果没有更多选项，就加上「Back」按钮，返回第一页 next_str/back_str <-- 修改 Next/Back 按钮的名称 back_next_color <-- 修改 Next/Back 按钮的文字颜色"

# ui/screens.rpy:266
translate chinese 232a6a05:

    # "\"option 1\": <-- Always visible \"option 2\" if hm: <-- Only visible if hm == True \"option 3\"(disable=hm): <-- Always visible but can't click on it and red if hm == True (can be paired with an \"if\" statement) ┐ \"option 4\"(style=\"custom_style\"): <-- Add style to the choice | <-- can be put in the same parenthesis \"option 5\"(if_solo=\"SOLO\"): <-- Change the name of the option if it's the only one showing | ┘"
    "「option 1」: <-- 始终可见 「option 2」 if hm: <-- 仅当 hm == True 时可见 「option 3」(disable=hm): <-- 始终可见，但点不了，且 hm == True 时变红（可与 if 语句搭配） ┐ 「option 4」(style=「custom_style」): <-- 给选项添加样式 | <-- 可以写在同一个括号里 「option 5」(if_solo=「SOLO」): <-- 当它是唯一显示的选项时，改掉该选项的名称 | ┘"

translate chinese strings:

    # game/ui/screens.rpy:356
    old "History"
    new "历史"

    # game/ui/screens.rpy:357
    old "Skip"
    new "跳过"

    # game/ui/screens.rpy:358
    old "Auto"
    new "自动"

    # game/ui/screens.rpy:359
    old "Save"
    new "保存"

    # game/ui/screens.rpy:360
    old "Prefs"
    new "设置"

    # game/ui/screens.rpy:372
    old "Q.Save"
    new "快存"

    # game/ui/screens.rpy:373
    old "Q.Load"
    new "快读"

    # game/ui/screens.rpy:423
    old "Start"
    new "开始"

    # game/ui/screens.rpy:431
    old "Load"
    new "读取"

    # game/ui/screens.rpy:433
    old "Preferences"
    new "设置"

    # game/ui/screens.rpy:437
    old "End Replay"
    new "结束回放"

    # game/ui/screens.rpy:441
    old "Main Menu"
    new "主菜单"

    # game/ui/screens.rpy:443
    old "About"
    new "关于"

    # game/ui/screens.rpy:445
    old "Credits"
    new "制作人员"

    # game/ui/screens.rpy:450
    old "Help"
    new "帮助"

    # game/ui/screens.rpy:493
    old "Support our work on Patreon, or check the about section for other ways to donate"
    new "在 Patreon 支持我们，或到关于页面了解其他捐助方式"

    # game/ui/screens.rpy:502
    old "Check out our website and webplayer:"
    new "看看我们的官网与网页版："

    # game/ui/screens.rpy:714
    old "Version [config.version!t]\n"
    new "版本 [config.version!t]"

    # game/ui/screens.rpy:720
    old "Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]"
    new "使用 {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only] 制作。 [renpy.license!t]"

    # game/ui/screens.rpy:759
    old "Game Backers - {color=#FF7780}P{/color}atrons of the {color=#FF7780}E{/color}ducational {color=#FF7780}R{/color}eforms {color=#FF7780}V{/color}enture"
    new "游戏赞助者：{color=#FF7780}教{/color}育{color=#FF7780}改{/color}革{color=#FF7780}冒{/color}险{color=#FF7780}的{/color}赞助人"

    # game/ui/screens.rpy:781
    old "Special Thanks"
    new "特别鸣谢"

    # game/ui/screens.rpy:782
    old "fan2016"
    new "fan2016"

    # game/ui/screens.rpy:783
    old "Mario Underground"
    new "Mario Underground"

    # game/ui/screens.rpy:784
    old "!Carter Stone"
    new "!Carter Stone"

    # game/ui/screens.rpy:785
    old "Gegecucu"
    new "Gegecucu"

    # game/ui/screens.rpy:786
    old "Kthunda"
    new "Kthunda"

    # game/ui/screens.rpy:787
    old "Phil5k"
    new "Phil5k"

    # game/ui/screens.rpy:788
    old "TheMaskedEditor"
    new "TheMaskedEditor"

    # game/ui/screens.rpy:801
    old "{i}Join {color=#FF7780}PERV{/color} - become a backer on Patreon"
    new "{i}加入 {color=#FF7780}PERV{/color} - 在 Patreon 上成为赞助者"

    # game/ui/screens.rpy:869
    old "Give your save a name: "
    new "为存档命名："

    # game/ui/screens.rpy:869
    old "Search to Load by name: "
    new "按名称搜索读取："

    # game/ui/screens.rpy:899
    old "Automatic Punishment Saves (9)"
    new "惩罚自动存档（9）"

    # game/ui/screens.rpy:971
    old "Punishment Autosave: "
    new "惩罚自动存档："

    # game/ui/screens.rpy:973
    old "Nothing to Load"
    new "没有可读取的存档"

    # game/ui/screens.rpy:975
    old "Can't Make \nManual Autosaves"
    new "无法手动创建自动存档"

    # game/ui/screens.rpy:977
    old "New Save Here\n\n{i}(make new name){/i}"
    new "在此新建存档 {i}（另起新名）{/i}"

    # game/ui/screens.rpy:982
    old "{#file_time}%A, %B %d %Y, %H:%M"
    new "{#file_time}%Y年%m月%d日 %H:%M"

    # game/ui/screens.rpy:982
    old "empty slot"
    new "空档位"

    # game/ui/screens.rpy:999
    old "{#auto_page}Auto"
    new "{#auto_page}自动"

    # game/ui/screens.rpy:1002
    old "{#quick_page}Quick"
    new "{#quick_page}快速"

    # game/ui/screens.rpy:1005
    old "«"
    new "«"

    # game/ui/screens.rpy:1011
    old "<"
    new "<"

    # game/ui/screens.rpy:1015
    old ">"
    new ">"

    # game/ui/screens.rpy:1023
    old "Page"
    new "页码"

    # game/ui/screens.rpy:1183
    old "Display"
    new "显示"

    # game/ui/screens.rpy:1184
    old "Window"
    new "窗口"

    # game/ui/screens.rpy:1185
    old "Fullscreen"
    new "全屏"

    # game/ui/screens.rpy:1189
    old "Rollback Side"
    new "回滚侧"

    # game/ui/screens.rpy:1191
    old "Left"
    new "左"

    # game/ui/screens.rpy:1192
    old "Right"
    new "右"

    # game/ui/screens.rpy:1197
    old "Unseen Text"
    new "未读文本"

    # game/ui/screens.rpy:1198
    old "After Choices"
    new "选择后"

    # game/ui/screens.rpy:1199
    old "Transitions"
    new "转场"

    # game/ui/screens.rpy:1215
    old "Game Mode"
    new "游戏模式"

    # game/ui/screens.rpy:1217
    old "Normal"
    new "普通"

    # game/ui/screens.rpy:1218
    old "Easy"
    new "简单"

    # game/ui/screens.rpy:1228
    old "Text Speed"
    new "文字速度"

    # game/ui/screens.rpy:1232
    old "Auto-Forward Time"
    new "自动前进时间"

    # game/ui/screens.rpy:1239
    old "Music Volume"
    new "音乐音量"

    # game/ui/screens.rpy:1246
    old "Sound Volume"
    new "音效音量"

    # game/ui/screens.rpy:1252
    old "Test"
    new "测试"

    # game/ui/screens.rpy:1384
    old "The dialogue history is empty."
    new "对话历史为空。"

    # game/ui/screens.rpy:1454
    old "Keyboard"
    new "键盘"

    # game/ui/screens.rpy:1455
    old "Mouse"
    new "鼠标"

    # game/ui/screens.rpy:1458
    old "Gamepad"
    new "手柄"

    # game/ui/screens.rpy:1471
    old "Enter"
    new "回车键"

    # game/ui/screens.rpy:1472
    old "Advances dialogue and activates the interface."
    new "推进对话并操作界面。"

    # game/ui/screens.rpy:1475
    old "Space"
    new "空格键"

    # game/ui/screens.rpy:1476
    old "Advances dialogue without selecting choices."
    new "推进对话，但不选择选项。"

    # game/ui/screens.rpy:1479
    old "Arrow Keys"
    new "方向键"

    # game/ui/screens.rpy:1480
    old "Navigate the interface."
    new "在界面中导航。"

    # game/ui/screens.rpy:1483
    old "Escape"
    new "Esc 键"

    # game/ui/screens.rpy:1484
    old "Accesses the game menu."
    new "打开游戏菜单。"

    # game/ui/screens.rpy:1487
    old "Ctrl"
    new "Ctrl 键"

    # game/ui/screens.rpy:1488
    old "Skips dialogue while held down."
    new "按住时跳过对话。"

    # game/ui/screens.rpy:1491
    old "Tab"
    new "Tab 键"

    # game/ui/screens.rpy:1492
    old "Toggles dialogue skipping."
    new "切换跳过对话。"

    # game/ui/screens.rpy:1495
    old "Page Up"
    new "Page Up 键"

    # game/ui/screens.rpy:1496
    old "Rolls back to earlier dialogue."
    new "回滚到之前的对话。"

    # game/ui/screens.rpy:1499
    old "Page Down"
    new "Page Down 键"

    # game/ui/screens.rpy:1500
    old "Rolls forward to later dialogue."
    new "前进到之后的对话。"

    # game/ui/screens.rpy:1504
    old "Hides the user interface."
    new "隐藏用户界面。"

    # game/ui/screens.rpy:1508
    old "Takes a screenshot."
    new "截图。"

    # game/ui/screens.rpy:1512
    old "Toggles assistive {a=https://www.renpy.org/l/voicing}self-voicing{/a}."
    new "切换辅助{a=https://www.renpy.org/l/voicing}自动朗读{/a}。"

    # game/ui/screens.rpy:1518
    old "Left Click"
    new "左键点击"

    # game/ui/screens.rpy:1522
    old "Middle Click"
    new "中键点击"

    # game/ui/screens.rpy:1526
    old "Right Click"
    new "右键点击"

    # game/ui/screens.rpy:1530
    old "Mouse Wheel Up\nClick Rollback Side"
    new "滚轮向上，点击回滚侧"

    # game/ui/screens.rpy:1534
    old "Mouse Wheel Down"
    new "滚轮向下"

    # game/ui/screens.rpy:1541
    old "Right Trigger\nA/Bottom Button"
    new "右扳机，A／下键"

    # game/ui/screens.rpy:1545
    old "Left Trigger\nLeft Shoulder"
    new "左扳机，左肩键"

    # game/ui/screens.rpy:1549
    old "Right Shoulder"
    new "右肩键"

    # game/ui/screens.rpy:1554
    old "D-Pad, Sticks"
    new "方向键、摇杆"

    # game/ui/screens.rpy:1558
    old "Start, Guide"
    new "开始键、导航键"

    # game/ui/screens.rpy:1562
    old "Y/Top Button"
    new "Y／上键"

    # game/ui/screens.rpy:1565
    old "Calibrate"
    new "校准"

    # game/ui/screens.rpy:1640
    old "The girls are sad you are leaving. Visit our Patreon page to cheer them up:"
    new "女孩们舍不得你走。去我们的 Patreon 页面让她们打起精神："

    # game/ui/screens.rpy:1642
    old "Thanks for visiting our Patreon page! If you enjoy our work please consider making a donation."
    new "感谢访问我们的 Patreon 页面！如果你喜欢我们的作品，请考虑捐赠。"

    # game/ui/screens.rpy:1651
    old "Play the game online\nwith our free webplayer\non our offical website:"
    new "在我们的官网用免费网页播放器在线游玩："

    # game/ui/screens.rpy:1724
    old "Skipping"
    new "跳过中"

