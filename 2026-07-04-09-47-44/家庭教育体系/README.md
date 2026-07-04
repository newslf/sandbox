# 家长的养育工具箱 · 5岁+家庭教育体系

> 交互式家庭教育体系页面，纯 HTML/CSS/JS，零外部依赖，离线可用。

## 目录结构

```
家庭教育体系/
├── index.html                 # 主入口（HTML 结构 + 引用 CSS/JS）
├── README.md                  # 本文件
│
├── css/                       # 样式模块（12 个文件）
│   ├── variables.css          #   CSS 变量（亮色/暗色双主题）
│   ├── base.css               #   Reset、基础排版、布局容器
│   ├── navigation.css         #   导航栏、移动端菜单、返回顶部
│   ├── hero.css               #   Hero 区域、框架全景 SVG 图
│   ├── beliefs.css            #   核心信念卡片（hover 展开）
│   ├── how-to-teach.css       #   言传身教对照表、博弈论动画、陷阱手风琴
│   ├── dimensions.css         #   五大维度 Tab 切换器
│   ├── daily-practice.css     #   陪伴光谱、3秒观察流程图、翻转卡片、影响链路
│   ├── consensus.css          #   夫妻共识卡片网格 + toggle 开关
│   ├── checklist.css          #   每日自查清单 + 庆祝动画
│   ├── components.css         #   口诀卡片、页脚、Modal 弹窗
│   └── responsive.css         #   响应式断点（1023px / 767px / reduced-motion）
│
├── js/                        # 脚本模块（10 个文件）
│   ├── data.js                #   静态数据（spectrumData、mantraText）
│   ├── theme.js               #   亮/暗主题切换 + localStorage 持久化
│   ├── navigation.js          #   移动端汉堡菜单、滚动高亮、返回顶部
│   ├── game-theory.js         #   博弈路径动画（逐节点点亮）
│   ├── dimensions.js          #   Tab 切换 + 键盘导航 + 进度条
│   ├── spectrum.js            #   陪伴光谱 tooltip 交互
│   ├── consensus.js           #   共识 toggle + localStorage 持久化
│   ├── checklist.js           #   自查清单：勾选、打卡历史、连续天数、confetti、重置
│   ├── mantra.js              #   口诀一键复制到剪贴板
│   └── main.js                #   初始化入口（loadChecklist + updateDimProgress）
│
└── assets/                    # 静态资源目录
    └── icons/                 #   SVG 图标（当前内联在 HTML 中，可按需抽取）
```

## JS 加载顺序

```
data.js → theme.js → navigation.js → game-theory.js → dimensions.js
→ spectrum.js → consensus.js → checklist.js → mantra.js → main.js
```

**顺序约束**：
- `data.js` 必须最先加载（`spectrumData`、`mantraText` 被后续模块引用）
- `main.js` 必须最后加载（调用 `loadChecklist()` 和 `updateDimProgress()`）
- `checklist.js` 必须在 `main.js` 之前（定义 `loadChecklist`）

## 快速开始

直接用浏览器打开 `index.html` 即可，无需服务器、无需构建工具。

```bash
# 或用本地服务器（可选）
cd 家庭教育体系
python -m http.server 8080
# 访问 http://localhost:8080
```

## 技术规格

| 项目 | 规格 |
|------|------|
| 外部依赖 | 零 |
| 构建工具 | 不需要 |
| 文件总数 | 24（1 HTML + 12 CSS + 10 JS + 1 README） |
| 浏览器兼容 | Chrome 88+ / Safari 14+ / Firefox 87+ |
| 离线可用 | 是 |
| 字体 | PingFang SC / Hiragino Sans GB / Microsoft YaHei |

## 功能清单

| # | 功能 | 对应模块 |
|---|------|---------|
| 1 | 亮/暗主题切换 | theme.js + variables.css |
| 2 | 粘性导航 + 滚动高亮 | navigation.js + navigation.css |
| 3 | 移动端汉堡菜单 | navigation.js + navigation.css |
| 4 | 框架全景 SVG 导航图 | hero.css |
| 5 | 核心信念卡片展开/收起 | beliefs.css |
| 6 | 言传身教对照表 | how-to-teach.css |
| 7 | 博弈路径逐节点动画 | game-theory.js + how-to-teach.css |
| 8 | 博弈陷阱手风琴 | how-to-teach.css |
| 9 | 五维度 Tab 切换 + 键盘导航 | dimensions.js + dimensions.css |
| 10 | Tab 查看进度条 | dimensions.js + dimensions.css |
| 11 | 陪伴光谱 tooltip | spectrum.js + daily-practice.css |
| 12 | 四种反应 3D 翻转卡片 | daily-practice.css |
| 13 | 3秒观察法 SVG 流程图 | daily-practice.css |
| 14 | 四分支 details 展开 | daily-practice.css |
| 15 | 夫妻共识 toggle + 持久化 | consensus.js + consensus.css |
| 16 | 每日自查清单 + localStorage | checklist.js + checklist.css |
| 17 | 连续打卡天数 + 7天历史圆点 | checklist.js + checklist.css |
| 18 | 全部完成 confetti 庆祝 | checklist.js + checklist.css |
| 19 | 口诀一键复制 | mantra.js + components.css |
| 20 | 返回顶部浮动按钮 | navigation.js + navigation.css |
| 21 | 打印此页 | components.css |
| 22 | 重置确认 Modal | checklist.js + components.css |
| 23 | 响应式三档断点 | responsive.css |
| 24 | prefers-reduced-motion 降级 | responsive.css |

## CSS 变量速查

```css
/* 主色 */
--accent: #E07A5F;        /* 赤陶色，CTA / 强调 */
--success: #81B29A;       /* 鼠尾草绿，正面 / 达成 */
--danger: #E07A5F;        /* 同 accent，警示 */

/* 背景 */
--bg: #FDFBF7;            /* 暖白 */
--card-bg: #FFFFFF;       /* 卡片 */
--code-bg: #F7F5F0;       /* 代码块 / 交替行 */

/* 文字 */
--text: #3D405B;          /* 主文字 */
--text-secondary: #8D8D8D;/* 次要 */
--text-muted: #B0AFA5;    /* 弱化 */

/* 暗色模式自动切换，见 variables.css [data-theme="dark"] */
```

## 维护指南

- **改颜色**：只改 `css/variables.css`，所有模块自动生效
- **加维度**：在 `index.html` 的 `.dim-tabs` 加 Tab 按钮 + `.dim-content` 加 Panel，CSS 自动适配
- **改自查项**：在 `index.html` 的 `.checklist-wrap` 加 `.checklist-item`，JS 自动适配（注意 `data-idx` 递增）
- **加共识项**：在 `.consensus-grid` 加 `.consensus-card`，`data-cc` 递增，JS 自动适配
