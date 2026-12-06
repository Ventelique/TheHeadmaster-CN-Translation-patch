# The Headmaster — 简体中文汉化补丁

> 适用于 **The Headmaster v0.17.3.7.public**（Ren'Py 8.5.2）
> 剧情对话 **74,523 / 74,523 条**，界面文本 **3,297 / 3,297 条**，全部翻译完成。

![主菜单](docs/screenshots/01-main-menu.png)

<sub>▲ 主菜单（左上角新增中国国旗，可随时切换语言）</sub>

---

## 一、这个补丁是什么

把《The Headmaster》的英文文本替换成简体中文的补丁。它**不修改游戏本体**（`scripts.rpa` 等原始资源一个字节都不动），只是往 `game/` 目录里增加几个文件，靠 Ren'Py 官方的翻译层（`game/tl/<语言>/`）生效。

因此：

- 随时可以一键切回英文，也可以整个删掉恢复原版；
- 旧存档照常读取；
- 游戏更新后原版内容不会损坏（只是新版本新增的对话不会自动有中文）。

---

## 二、安装方法（3 步）

1. 关闭游戏。
2. 把压缩包里的 **`game` 文件夹整个拖进游戏根目录**（就是有 `TheHeadmaster.exe` 的那个文件夹）。
   - 如果提示"目标已包含同名文件夹"，选 **合并**（不是替换）。
3. 启动游戏，界面即是中文。

安装完成后，游戏根目录应该长这样：

```
The Headmaster/
├── TheHeadmaster.exe
├── game/
│   ├── scripts.rpa        ← 原版，未改动
│   ├── images.rpa         ← 原版，未改动
│   ├── tl/
│   │   └── chinese/       ← ★ 新增：汉化文本（67 个文件）
│   ├── fonts/
│   │   └── cn/            ← ★ 新增：中文字体（6 个）
│   ├── gui/
│   │   └── chinese.png    ← ★ 新增：主菜单国旗
│   └── zz-chinese.rpy     ← ★ 新增：语言注册 + 字体映射
```

> Windows 资源管理器解压后是 `game` 文件夹；7-Zip / Bandizip 里请解压到"游戏根目录"，不要多套一层文件夹。

---

## 三、语言切换

- **默认就是中文**，第一次启动后会自动记住选择。
- 切回英文：主菜单左上角点 **英国国旗**；或进入游戏后 `设置 → Language → English`。
- 切回中文：点 **中国国旗**，或 `设置 → Language → 简体中文`。

---

## 四、卸载 / 还原英文原版

删除下面四项即可，游戏会完全恢复到英文原版（存档不受影响）：

```
game/tl/chinese/
game/fonts/cn/
game/gui/chinese.png
game/zz-chinese.rpy       （以及自动生成的 zz-chinese.rpyc）
```

---

## 五、常见问题

**Q：文字显示成方块 / 乱码？**
A：说明 `game/fonts/cn/` 没装好。检查该目录下是否有 6 个字体文件（`.otf` / `.ttf`），路径必须是 `游戏根目录/game/fonts/cn/`。

**Q：安装后还是英文？**
A：① 确认解压出来的是 `game/tl/chinese/`（而不是 `game/tl/chinese/chinese/`）；② 在主菜单点中国国旗，或 `设置 → Language → 简体中文`。

**Q：为什么有些地方还是英文？**
A：见下面第六节，那些文字写死在游戏代码/图片里，改不了。

**Q：游戏更新到新版本还能用吗？**
A：大部分可以，旧内容仍是中文；新版本新增的剧情会显示英文。等补丁更新即可（见第七节）。

**Q：会影响成就/存档/正版验证吗？**
A：不会。补丁只是新增文本文件，不改动 `.rpa` 原始资源。

**Q：macOS / Linux 能用吗？**
A：可以，同样的文件放到对应游戏目录的 `game/` 下即可（Ren'Py 跨平台）。

---

## 六、仍然保留英文的部分（有意为之）

这些文字写在游戏**代码逻辑或美术图片**里，不属于可翻译文本，强行改动会破坏游戏运行：

| 位置 | 内容 | 原因 |
|---|---|---|
| 左上角 HUD | `Wednesday` / `Day 3` | `weekday` 变量被 `if weekday == "Friday"` 等大量事件判断直接比较，翻译会让所有日程事件失效 |
| 顶栏六项属性 | `grades` `discipline` `popularity` `horniness` `influence` `money` | 来自 `register_stat()` 的 Python 字符串，未经 `_()` 标记 |
| 读档/存档界面左上角 | `Load` / `Save` | 源码用 `"{color="+tcol[title]+"}"+title+"{/color}"` 拼接，并以英文标题作取色字典键，替换会 `KeyError` |
| 设置界面 | 小标题 `Language` | 源码 `label ("Language")` 未包 `_()` |
| 标题画面 | `THE HEADMASTER`、工作室 logo、Patreon | 美术图片（`gui/logo.png` 等），不是文本 |
| 其他 | 邮箱、网址、字体名、`£`、玩家自填姓名 | 按本地化规范保留 |

合计不到 20 个词，且多为界面标签，不影响剧情阅读。

---

## 七、补丁内容与更新

### 文件构成

| 路径 | 内容 |
|---|---|
| `game/tl/chinese/**` | 67 个翻译文件，与原始脚本路径一一对应，共 74,523 个 `translate chinese` 块 + 3,297 条界面字符串 |
| `game/fonts/cn/` | 思源黑体（Regular/Bold）、思源宋体（Regular/Bold）、站酷快乐体、马善政毛笔字 |
| `game/gui/chinese.png` | 主菜单国旗图标 |
| `game/zz-chinese.rpy` | 注册"简体中文"语言项、字体替换表、首次启动默认中文 |

### 字体说明

原版用了 11 种英文字体，补丁通过 `config.font_replacement_map` 一一映射到中文字体，保留了原本"印刷体 / 手写体 / 装饰标题"的层次：

| 原版字体 | 中文替代 |
|---|---|
| DejaVuSans | 思源黑体 Regular / Bold |
| times-new-roman、old-stamper、CinzelDecorative | 思源宋体 |
| Kalam、comic-book-400 | 站酷快乐体（手写感） |
| HomemadeApple | 马善政毛笔字（书法感） |
| Firestarter_Z | 思源黑体 Bold |

字体已做子集化处理（保留全部 GB2312 + 补丁用到的全部字符），体积从 48 MB 压到 16 MB，并已静态校验：**补丁中出现的每一个汉字在对应字体中都有字形**。

### 版本更新

汉化文本是"原文哈希 → 译文"的映射。如果游戏出了新版本，需要：

1. 重新解包 `scripts.rpa`，用 Ren'Py 的 `translate` 命令生成新的翻译骨架；
2. 用翻译记忆库（TM）把已翻译的句子自动套回去；
3. 只翻译新增部分。

仓库维护者可以联系作者获取 `text2zh.json`（6.6 万条原文→译文记忆库）和配套脚本。

---

## 八、授权与鸣谢

- **游戏本体**版权归原作者 [Altos and Herdone](https://www.altosandherdone.com) 所有。本补丁仅为非商业性质的语言补丁，请支持正版。
- **字体**：
  - Noto Sans SC / Noto Serif SC — © Google，SIL Open Font License 1.1
  - ZCOOL KuaiLe — © ZCOOL，SIL Open Font License 1.1
  - Ma Shan Zheng — © The Ma Shan Zheng Project Authors，SIL Open Font License 1.1

  完整授权文本见 [`OFL.txt`](OFL.txt)。
- 原文包含成人向内容，本补丁**如实翻译、未做删减或弱化**，请成年玩家自行判断。

---

## 九、已知小问题

- 中文比英文短，个别按钮的居中/换行会有 1～2 像素的视觉差异，不影响使用。
- 极少数装饰性字体（手写体）不包含个别生僻符号（如 `↠`），遇到时会以替代字符显示。
- 游戏更新后，新增剧情不会自动带上中文。

---

## 十、仓库结构

```
.
├── README.md                  ← 本文件（安装与使用说明）
├── LICENSE-FONTS.md           ← 字体授权说明
├── OFL.txt                    ← SIL Open Font License 1.1 全文
├── dist/
│   └── TheHeadmaster-CN-Translation-v0.17.3.7.zip   ← 一键安装包（解压后合并即可）
├── game/                      ← 补丁文件本体（可直接覆盖到游戏目录）
│   ├── tl/chinese/            ← 67 个翻译文件
│   ├── fonts/cn/              ← 6 个中文字体
│   ├── gui/chinese.png
│   └── zz-chinese.rpy
└── docs/screenshots/          ← 效果截图
```

想要「下载即用」请直接取 dist/ 里的 zip；想查看/比对译文请浏览 game/tl/chinese/。