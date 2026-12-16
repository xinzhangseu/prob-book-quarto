# ElegantBook PDF Format Extension for Quarto

将 ElegantBook LaTeX 模板的视觉样式完整移植到 Quarto 的自定义 PDF 格式扩展，
同时兼容 HTML 输出。面向中文学术写作场景（数学、统计、金融等领域）。

## 功能概览

### PDF 输出（核心）

- **标题页** — 自定义 `\maketitle`：封面图片 + 色条 + 标题信息 + logo 叠加
- **页面版式** — 页眉居中显示章名，章首页底部居中页码；目录页码大写罗马数字（I, II, III…）；章从奇数页起始
- **定理环境** — 12 种 tcolorbox 彩色框，带花色符号结尾
  - 定义类（绿色框 ♣）：definition, example, exercise, problem
  - 定理类（橙色框 ♥）：theorem, lemma, corollary, axiom, postulate
  - 命题类（蓝色框 ♠）：proposition, note, assumption, conclusion, property
- **中文全流程** — 定理标签、目录标题、参考文献标题均为中文；PDF 默认使用 TeX Live 自带的 Fandol 字体
- **参考文献** — natbib 编号制 + `plainnat-doi.bst`（DOI 超链接支持），引用格式 `[1]`, `[1,2,5]`
- **特殊环境** — introduction（章节导读 double-column 框）、problemset（章后习题，装饰标题）
- **公式编号** — 仅带 `{#eq-xxx}` 标签的公式编号，无标签公式不编号；编号格式 `(1.1)`, `(1.2)` 按章编号；交叉引用自动加括号

### HTML 输出（辅助）

- 页面样式与 [quarto-elegantbook-pdf-r1](https://github.com/xinzhangseu/quarto-elegantbook-pdf-r1/tree/6062b03a427185b8f6c719fac28f734ecae9a7ae) 对齐：300px 侧栏、870px 正文容器、16px 正文、1.7 倍行高及相同的标题层级和明暗主题；保留当前页子节导航和 Giscus 评论区
- 基于 cosmo 主题的自定义 SCSS（亮色/暗色双主题）
- Font Awesome 图标（页脚 ORCID / GitHub / Creative Commons 等）
- 可变章节标题（`[3]{.chapter-number}`）、自定义 callout 样式
- 侧边栏导航、页面搜索；当前章下显示正文二级标题（与 Prob-SEU 一致），支持锚点跳转和滚动高亮，并保留独立小节页面导航
- 概率论四章采用“一节一页”：`chapter/P1.qmd` 至 `P4.qmd` 是章导读，`chapter/P1/01.qmd` 等是节正文，`review.qmd` 是章末小结与复习；页底按“章导读 → 各节 → 小结与复习 → 下一章导读”导航
- 第 3 章按数学专业本科生的学习顺序编排为十节，配有分层习题、提示和经典著作阅读建议；内容组织与数学审校要点见 [第 3 章修订说明](docs/chapter3-revision.md)

### 双格式公用

- 同一套 `.qmd` 源文件，通过 `html` / `pdf` project profile 分别生成两种格式
- 交叉引用（`@thm:label`、`@def:label`）在两种格式间通用

## 项目结构

```
quarto-elegantbook-pdf/
├── _quarto.yml                          # 项目配置（含标题页内嵌 LaTeX）
├── _quarto-html.yml                     # HTML 章节清单
├── _quarto-pdf.yml                      # 自动生成的 PDF 章节清单
├── _variables.yml                       # 模板变量（ORCID, GitHub, PGP 等）
├── references.bib                       # 参考文献数据库
├── styles.css                           # HTML 布局 CSS
├── sidebar-sections.html                # 章/独立小节页面导航与当前页二级标题
├── theme.scss / theme-dark.scss         # HTML 亮色/暗色主题
├── div-environments.lua                 # Lua 过滤器（环境映射 + 页码控制）
├── scripts/
│   └── build_pdf_sources.py             # 合并分节 qmd，生成连续 PDF 章节源
├── pdf-merged/                           # 由合并脚本生成的 PDF 章节
├── images/
│   ├── cover.jpg                        # 封面图片
│   ├── logo-blue.png                    # ElegantBook logo
│   └── openscapes_hex.png              # 侧边栏图标
├── index.qmd                            # 首页 / 引言
├── chap1.qmd                            # 测试章 1
├── chap2.qmd                            # 测试章 2
├── ref.qmd                              # 参考文献页
├── template_chapter1.qmd                # 模板章（随机控制理论 / SDE）
└── _extensions/
    ├── elegantbook/                     # 格式扩展（核心）
    │   ├── _extension.yml              # 扩展元数据 & LaTeX 配置
    │   ├── div-environments.lua        # 扩展内 Lua 过滤器（定理环境）
    │   ├── math-no-auto-number.lua     # Lua 过滤器（公式编号控制：仅标签公式编号）
    │   ├── orcidlink.sty               # ORCID 图标 LaTeX 包
    │   ├── plainnat-doi.bst            # BibTeX 样式（DOI 支持）
    │   ├── includes/
    │   │   ├── header-includes.tex     # LaTeX 导言区（颜色/字体/定理/页眉页脚/标题页/公式引用括号）
    │   │   └── before-body.tex         # 文档体起始定义（定理环境重定义）
    │   └── partials/
    │       ├── title.tex               # 标题元数据模板
    │       ├── author.tex              # 作者渲染模板
    │       ├── affiliation.tex         # 机构渲染模板
    │       ├── before-bib.tex          # 参考文献页眉抑制
    │       └── after-body.tex          # 作者简介（bio）
    └── quarto-ext/
        └── fontawesome/                # Font Awesome 扩展（HTML 图标短代码）
```

## 安装

### 方法一：本地使用（推荐）

将 `_extensions/elegantbook/` 目录复制到你的 Quarto 项目根目录：

```bash
cp -r quarto-elegantbook-pdf/_extensions/elegantbook/ your-project/_extensions/
```

如果你的项目需要 Font Awesome 图标（HTML 输出），一并复制：

```bash
cp -r quarto-elegantbook-pdf/_extensions/quarto-ext/fontawesome/ your-project/_extensions/quarto-ext/
```

### 方法二：Quarto 全局安装

```bash
quarto add /path/to/quarto-elegantbook-pdf/_extensions/elegantbook
```

## 快速开始

### 最小 `_quarto.yml`

```yaml
project:
  type: book
  output-dir: _book

book:
  title: "你的书名"
  author:
    - name: 作者名
      affiliations:
        - name: 机构名
          department: 系所
          city: 城市
          country: 国家
  chapters:
    - index.qmd
    - chapter1.qmd
    - chapter2.qmd
    - references.qmd

bibliography: references.bib

format:
  elegantbook-pdf:
    pdf-engine: xelatex
    keep-tex: true                    # 保留中间 .tex 文件（调试用）
    toc: true
    toc-depth: 2                      # 1=仅章标题, 2=章+节标题
    number-sections: true
    filters:
      - div-environments.lua
    include-in-header:
      - text: |
          \subtitle{你的副标题}
          \institute{你的机构全称}
          \version{v1.0}

  html:
    lang: zh
    theme: cosmo
    toc: false
```

### 标题页定制

在 `_quarto.yml` 的 `elegantbook-pdf` 格式下，通过 `include-in-header` 内嵌 LaTeX 代码设置副标题、机构和版本：

```yaml
include-in-header:
  - text: |
      \subtitle{你的副标题}
      \institute{你的机构全称}
      \version{v1.0}
```

### 编译

本仓库的 HTML 与 PDF 使用不同的 project profile，必须同时指定 profile 和输出格式：

```bash
# 生成 HTML
quarto render --profile html --to html

# 合并分节源文件并生成 PDF
python3 scripts/build_pdf_sources.py
quarto render --profile pdf --to elegantbook-pdf
```

`scripts/build_pdf_sources.py` 读取 `_quarto-html.yml` 和原始 `.qmd`，不依赖生成后的
HTML 文件。GitHub Actions 虽然先构建 HTML，再执行合并脚本，但这只是工作流顺序，
不是数据依赖。

概率论节页面使用 `.book-section` 标记，正文标题比连续 PDF 提升一级；合并脚本
会恢复标题层级、重定位图片链接，并去掉仅供网页使用的导读目录和复习页包装标题。
`.book-review` 页中的小结与复习标题保留在 PDF 中，不额外增加节号。
增删或调整节的顺序时，同步编辑 `_quarto-html.yml`；PDF 按该清单合并。

```bash
python3 -m unittest discover -s scripts -p 'test_*.py'
```

### RStudio 本地构建

推荐在 RStudio 中打开本项目后，切换到底部的 **Terminal** 面板并运行：

```bash
./scripts/build_local.sh
```

如果脚本没有执行权限，也可以运行：

```bash
bash scripts/build_local.sh
```

该脚本会检查 Quarto、R、Python、CJK 字体和 `rsvg-convert`，然后按照 GitHub
Actions 相同的顺序执行以下步骤：

1. 使用 `html` profile 构建网站；
2. 合并分节 QMD，重新生成 PDF profile；
3. 使用 `pdf` profile 构建连续 PDF；
4. 将 PDF 复制到 `_book/`，将本次编译生成的 TeX 源码移到同一目录；
5. 构建成功后使用默认浏览器打开 `_book/index.html`。

生成文件位于：

- HTML：`_book/index.html`
- 连续 PDF：`_book-pdf/ElegantBook-PDF-Template.pdf`
- 网站中提供下载的 PDF：`_book/ElegantBook-PDF-Template.pdf`
- 对应的 TeX 源码：`_book/ElegantBook-PDF-Template.tex`

从 `main` 成功发布到 `gh-pages` 后，GitHub Actions 会将同一次构建的 PDF
和 TeX 同步到 `main` 的 `_book/` 目录。只要其中一个文件有变化，就会自动
创建一次提交。下次编辑前可运行 `git pull --ff-only` 获取这次更新。
本地构建不会自动提交。直接运行
`quarto render --profile pdf --to elegantbook-pdf` 时，Quarto 将 TeX 写到
仓库根目录，该临时文件由 Git 忽略。

如果某次只想构建、不自动打开浏览器，可运行：

```bash
OPEN_BUILD_OUTPUT=0 ./scripts/build_local.sh
```

完整脚本已经显式指定 `--profile html` 和 `--profile pdf`，也会主动运行
`scripts/build_pdf_sources.py`。因此，若以后统一使用该脚本，以下两项不是必需的：

- `_quarto.yml` 中的 `profile.group`；
- `_quarto.yml.local` 中调用合并脚本的 `pre-render`。

仍须保留 `_quarto-html.yml`、由合并脚本生成的 `_quarto-pdf.yml`，以及两个构建
脚本。`profile.group` 和本地 `pre-render` 只在继续使用 RStudio 普通
**Render/Build** 按钮时有用；同时保留本地 `pre-render` 会让 PDF 合并脚本执行
两次，但结果不受影响。

脚本只复现构建过程，不执行 `gh-pages` 部署。GitHub Actions 继续使用
`.github/workflows/deploy-pages.yml` 中的显式调用：

```bash
python3 scripts/build_pdf_sources.py
quarto render --profile pdf --to elegantbook-pdf
```

## 本地编译故障排查

### `Book contents must include a home page`

**原因**：直接运行 `quarto render --to ...` 时没有启用 profile，基础
`_quarto.yml` 中没有 `book.chapters`；章节清单位于 `_quarto-html.yml` 或
`_quarto-pdf.yml`。

**解决**：使用完整命令：

```bash
quarto render --profile html --to html
quarto render --profile pdf --to elegantbook-pdf
```

也可以通过 `_quarto.yml` 的 `profile.group` 为 RStudio 设置默认 profile。

### 选择 Noto 后提示 `Noto Serif CJK SC` 字体缺失

默认 Fandol 配置不需要安装额外的系统中文字体。如果在 `_quarto.yml` 中改用
Noto，可以设置：

```yaml
CJKmainfont: "Noto Serif CJK SC"
CJKsansfont: "Noto Sans CJK SC"
CJKmonofont: "Noto Sans Mono CJK SC"
```

macOS 可使用 Homebrew 安装缺少的简体中文衬线字体：

```bash
brew install --cask font-noto-serif-cjk-sc
```

安装后重启 RStudio。可在 RStudio Console 中检查：

```r
system("fc-match 'Noto Serif CJK SC'")
```

### TeX Live 跨年度更新失败

典型信息：

```text
Local TeX Live (2025) is older than remote repository (2026).
Cross release updates are only supported with update-tlmgr-latest.
```

这通常发生在 Quarto 因字体或宏包缺失而尝试自动下载依赖时。先安装缺少的系统字体；
如果确实缺少 LaTeX 宏包，则将 TeX Live/TinyTeX 升级到与远程仓库相同的年度版本。

### `Command \theexample undefined`

**原因**：`before-body.tex` 重定义 `\theexample` 时假定 Quarto 已创建 `example`
计数器。本地使用陈旧的 `pdf-merged` 文件时，Quarto 可能没有看到带
`{#exm-...}` 标签的示例，因此不会创建该计数器。GitHub Actions 每次都会先执行
合并脚本，所以通常不会触发该错误。

**首先执行**：

```bash
python3 scripts/build_pdf_sources.py
quarto render --profile pdf --to elegantbook-pdf
```

若模板需要兼容完全没有带标签示例或练习的书籍，可在 `before-body.tex` 的
`\renewcommand{\theexample}` 之前增加防御性定义：

```latex
\makeatletter
\@ifundefined{c@example}{\newcounter{example}[chapter]}{}
\@ifundefined{c@exercise}{\newcounter{exercise}[chapter]}{}
\makeatother
```

应同时处理 `example` 和 `exercise`，否则修复前者后可能继续出现
`\theexercise undefined`。

### `Could not convert a SVG to a PDF`

PDF 构建需要将 `chapter/assets/*.svg` 转换为 PDF。macOS 安装 `librsvg`：

```bash
brew install librsvg
rsvg-convert --version
```

安装后重启 RStudio，并在 RStudio Console 中确认：

```r
Sys.which("rsvg-convert")
```

应返回类似 `/opt/homebrew/bin/rsvg-convert` 的路径。

### GitHub 有 CSS，本地预览没有

GitHub Actions 不会额外注入 CSS；HTML 样式来自 `_quarto.yml` 中的
`format.html` 配置。不要在 `_quarto-html.yml` 中添加：

```yaml
format: html
```

profile 中的该标量会替换完整的 HTML format 配置，导致 `styles.css`、
`theme.scss`、`theme-dark.scss` 和明暗主题切换失效。`_quarto-html.yml` 只保留
`book.chapters`，编译时通过 `--to html` 选择格式。

重新编译后若浏览器仍显示旧样式，macOS 下使用 `Command + Shift + R` 强制刷新。

## 支持的环境

在 `.qmd` 文件中使用 fenced div 语法调用环境。带 `*` 的为不编号版本。

### 定理类环境

| 环境 | 颜色 | 符号 | .qmd 语法 |
|------|------|------|-----------|
| 定义 (Definition) | 绿色框 | ♣ | `::: {#def-label}` 或 `::: {.definition}` |
| 定理 (Theorem) | 橙色框 | ♥ | `::: {#thm-label}` 或 `::: {.theorem}` |
| 引理 (Lemma) | 橙色框 | ♥ | `::: {#lem-label}` 或 `::: {.lemma}` |
| 推论 (Corollary) | 橙色框 | ♥ | `::: {.corollary}` |
| 命题 (Proposition) | 蓝色框 | ♠ | `::: {#prp-label}` 或 `::: {.proposition}` |
| 公理 (Axiom) | 橙色框 | ♥ | `::: {.axiom}` |
| 公设 (Postulate) | 橙色框 | ♥ | `::: {.postulate}` |

用法示例：

```markdown
::: {#thm-hjb}

**HJB 方程。** 值函数 $V(t,x)$ 满足以下 Hamilton-Jacobi-Bellman 方程：

$$ -\frac{\partial V}{\partial t} = \sup_{u \in U} \left\{ f(t,x,u) + \mathcal{L}^u V(t,x) \right\}, \quad V(T,x) = g(x). $$

:::

参见 @thm-hjb。
```

### 其他环境

| 环境 | .qmd 语法 | 编号 | PDF 标签 |
|------|-----------|------|----------|
| 例 (Example) | `::: {.example}` | 否 | 例 |
| 练习 (Exercise) | `::: {.exercise}` | 否 | 练习 |
| 问题 (Problem) | `::: {.problem}` | 否 | 问题 |
| 注 (Note) | `::: {.note}` | 否 | 注 |
| 证明 (Proof) | `::: {.proof}` | 否 | 证明 |
| 解 (Solution) | `::: {.solution}` | 否 | 解 |
| 注记 (Remark) | `::: {.remark}` | 否 | 注记 |
| 假设 (Assumption) | `::: {.assumption}` | 否 | 假设 |
| 结论 (Conclusion) | `::: {.conclusion}` | 否 | 结论 |
| 性质 (Property) | `::: {.property}` | 否 | 性质 |
| 自定义 (Custom) | `::: {.custom}` | 否 | 自定义 |

### 特殊环境

**章节导读 (Introduction)**：

```markdown
::: {.introduction}

本章主要内容：随机微分方程的基本理论、Itô 公式及其在金融中的应用。

:::
```

**章后习题 (Problemset)**：

```markdown
::: {.problemset}

1. 证明 Black-Scholes 公式满足 Black-Scholes PDE。
2. 推导随机最优控制问题的最大值原理。

:::
```

## 参考文献配置

扩展使用 `natbib` + `plainnat-doi.bst`（编号制）。

### 引用语法

| 语法 | 输出 |
|------|------|
| `@karatzas1991brownian` | `[1]` |
| `[@karatzas1991brownian; @yong1999sch]` | `[1,2]` |

### 参考文献页

在你的 `.qmd` 文件末尾创建参考页：

```markdown
# 参考文献 {.unnumbered}

::: {#refs}
:::
```

### 参考文献数据库

`references.bib` 为标准 BibTeX 格式。模板已预置约 80 条随机控制、金融数学、保险数学相关文献。

## 页面版式细节

| 特性 | 实现方式 |
|------|----------|
| 页眉居中 | `\fancyhead[C]{\leftmark}` — 显示当前章名 |
| 章首页页码 | `\fancypagestyle{plain}` 添加 `\fancyfoot[C]{\thepage}` |
| 目录页码 | `\maketitle` 末尾设置 `\pagenumbering{Roman}`；文档体起始处 Lua filter 注入 `\pagenumbering{arabic}` |
| 目录深度 | `_quarto.yml` → `toc-depth: 2`（章 + 节） |
| PDF 侧边书签 | PDF 的 `include-in-header` 使用 `bookmarksnumbered=true`、`bookmarksdepth=1` 和 `bookmarksopenlevel=1`，显示“章 → 节”层级及章节编号 |
| 章奇数页起始 | 重定义 `\cleardoublepage` 覆盖 `oneside` 下的默认行为 |
| 公式编号 | `\numberwithin{equation}{chapter}` + Lua 过滤器（仅标签公式编号） |
| 公式引用括号 | `header-includes.tex` 中重定义 `\ref` → 检测 `eq-` 前缀后包裹括号 |
| 参考文献页眉 | `before-bib.tex` 清除 running header |
| Bio 页无页码 | `after-body.tex` 开头 `\pagestyle{empty}` |
| 标题页日期 | 使用 `\zhtoday`（ctex 提供的中文日期，如 "2026 年 6 月 14 日"） |
| 标题页封面与色条 | `\nointerlineskip` 消除基线间距 |

## 公式编号控制

Quarto 默认对所有 display math（`$$...$$`）使用 `\begin{equation}` 环境（即全部编号）。本扩展通过 Lua 过滤器 `math-no-auto-number.lua` 实现：**仅带 `{#eq-xxx}` 标签的公式编号，无标签公式不编号**。

```markdown
$$ E = mc^2 $$                    <!-- 无编号 -->

$$ \nabla \cdot \mathbf{E} = \frac{\rho}{\varepsilon_0} $$ {#eq-maxwell}  <!-- 编号 (1.1) -->
```

公式交叉引用通过 `@eq-xxx` 语法，输出自动带括号：

```markdown
由 @eq-maxwell 可知...           <!-- PDF: 由 (1.1) 可知... -->
```

**技术实现**：

- `math-no-auto-number.lua` — 在 Pandoc AST 阶段拦截无标识符的 DisplayMath，转为 `RawInline("latex", "\\[...\\]")`
- `header-includes.tex` — 重定义 `\ref`（通过 xstring 检测 `eq-` 前缀）手动包裹括号，解决 Quarto 不使用 `\eqref{}` 的已知缺陷

## 颜色主题

当前使用 **Blue 主题**（默认）。颜色定义：

| 变量 | RGB | 用途 |
|------|-----|------|
| `structurecolor` | 60,113,183 | 章标题、页眉页脚、TOC |
| `main` | 0,166,82 | 定义类环境边框 |
| `second` | 255,134,24 | 定理类环境边框、封面导引线 |
| `third` | 0,174,247 | 命题类环境边框 |
| `winered` | rgb(0.5,0,0) | 超链接颜色 |
| `coverlinecolor` | RGB(255,134,24) | 封面底部色条 |

如需切换主题，编辑 `_extensions/elegantbook/includes/header-includes.tex` 中的颜色定义。

## 自定义指南

### 修改中文字体

当前字体由 `_quarto.yml` 的 `CJKmainfont`、`CJKsansfont` 和 `CJKmonofont`
配置。扩展提供 `CJKmainfontoptions`、`CJKsansfontoptions` 和
`CJKmonofontoptions`，可分别指定正规体、粗体、斜体和 CMap。为了让 YAML
保持字体配置的唯一来源，`header-includes.tex` 默认使用：

```latex
\usepackage[UTF8,scheme=plain,fontset=none]{ctex}
```

当前 Fandol 精细配置示例：

```yaml
CJKmainfontoptions:
  - "cmap=UniGB-UTF16-H"
  - "BoldFont=FandolSong-Bold.otf"
  - "ItalicFont=FandolKai-Regular.otf"
CJKsansfontoptions:
  - "cmap=UniGB-UTF16-H"
  - "BoldFont=FandolHei-Bold.otf"
CJKmonofontoptions:
  - "cmap=UniGB-UTF16-H"

format:
  elegantbook-pdf:
    CJKmainfont: "FandolSong-Regular.otf"
    CJKsansfont: "FandolHei-Regular.otf"
    CJKmonofont: "FandolFang-Regular.otf"
```

#### 使用 Fandol 的最简设置

如果不需要通过 YAML 分别控制粗体、斜体和等宽字体，最简便的方法是直接使用
`ctex` 自带的 Fandol 字体方案。

第一步，在 `_extensions/elegantbook/includes/header-includes.tex` 中将：

```latex
\usepackage[UTF8,scheme=plain,fontset=none]{ctex}
```

改为：

```latex
\usepackage[UTF8,scheme=plain,fontset=fandol]{ctex}
```

第二步，注释或删除 `_quarto.yml` 中的 CJK 字体及字体选项：

```yaml
# CJKmainfontoptions:
#   - "cmap=UniGB-UTF16-H"
#   - "BoldFont=FandolSong-Bold.otf"
#   - "ItalicFont=FandolKai-Regular.otf"
# CJKsansfontoptions:
#   - "cmap=UniGB-UTF16-H"
#   - "BoldFont=FandolHei-Bold.otf"
# CJKmonofontoptions:
#   - "cmap=UniGB-UTF16-H"

format:
  elegantbook-pdf:
    # CJKmainfont: "FandolSong-Regular.otf"
    # CJKsansfont: "FandolHei-Regular.otf"
    # CJKmonofont: "FandolFang-Regular.otf"
```

此时 `ctex` 会自动配置 FandolSong、FandolHei、FandolKai 和 FandolFang，
包括真正的粗体和楷体。Fandol 随 TeX Live/TinyTeX 提供，因此 macOS、本地
RStudio 和 GitHub Actions 不需要另行安装中文系统字体。

### 修改定理环境标签

编辑 `before-body.tex` 中 `\DeclareTColorBox` 的内部标题文本（如将 `定理` 改为 `Theorem`）。

### 修改标题页信息

直接编辑 `_quarto.yml` 中 `elegantbook-pdf` 格式下的 `include-in-header` 内嵌 LaTeX：

```yaml
include-in-header:
  - text: |
      \subtitle{新的副标题}
      \institute{新的机构名}
      \version{v2.0}
```

### 修改变量

编辑 `_variables.yml`：

```yaml
orcid: "0000-0001-2345-6789"
github-url: "https://github.com/yourname/yourrepo"
years: "2026"
```

## 依赖

### LaTeX 宏包

模板依赖以下 LaTeX 宏包（均为 TeX Live 标准分发）：

`geometry`, `xcolor`, `titlesec`, `fancyhdr`, `tcolorbox`, `enumitem`, `tikz`,
`bbding`, `manfnt`, `adforn`, `multicol`, `amsmath`, `amsthm`, `caption`,
`booktabs`, `multirow`, `natbib`, `etoolbox`, `ctex`, `hyperref`, `orcidlink`, `xstring`

### 字体

- **默认中文字体**：FandolSong、FandolHei、FandolKai、FandolFang（随 TeX Live/TinyTeX 提供）
- **可选中文字体**：Noto Serif/Sans/Mono CJK SC，或 XeLaTeX 可识别的其他字体
- **英文字体**：Times New Roman（需单独安装或通过 `mainfont` 配置）

### 其他

- Quarto ≥ 1.4
- XeLaTeX（`pdf-engine: xelatex`）
- Python 3（用于合并 PDF 章节源）
- `rsvg-convert`（由 `librsvg` 提供，用于将 SVG 插图转换为 PDF）

## 已知限制

1. **ElegantBook 特有功能不完整**：封面装饰花纹、版本历史表等功能尚未完全移植
2. **自定义字体依赖**：改用 Noto 或其他系统字体时，本地与 CI 环境都必须安装并能识别相同字体；默认 Fandol 不受此限制
3. **颜色主题固定为 Blue**：切换其他 ElegantBook 内置主题（Green, Cyan, Custom 等）需手动编辑 `header-includes.tex`
4. **PDF 编译需多次 xelatex + bibtex**：Quarto 自动处理，但首次编译较慢
5. **`page-footer` 中的 `{{< fa >}}` 短代码在 PDF 编译时报 warning**：这不影响 PDF 输出，可忽略；如需消除，将 `page-footer` 从 `book:` 层移到 `format: html:` 层

## 版本历史

- **未发布**
  - 增加三组独立的 CJK 字体选项，可从 `_quarto.yml` 分别配置正文、无衬线和等宽字体
  - 默认使用 Fandol 正规体、真实粗体、楷体和仿宋，并记录 `fontset=fandol` 最简配置
- **v1.0.0** (2026-06-13) — 初始版本
  - ElegantBook Blue 主题完整移植
  - 12 种定理环境 + 10 种其他环境 + introduction / problemset
  - natbib 编号制 + plainnat-doi.bst
  - 页眉居中、章首页页码、目录罗马数字、章奇数页起始
  - 中文标题页日期（`\zhtoday`）
  - 中文字体支持（macOS）
  - HTML 双主题（亮色/暗色）支持
  - 双格式（PDF + HTML）共用同一套 `.qmd` 源文件

## 许可证

ElegantBook 模板使用 [LPPL-1.3c](https://www.latex-project.org/lppl/lppl-1-3c/) 许可证。

本扩展在此基础上开发。

## 作者

Alex (AI Assistant)
