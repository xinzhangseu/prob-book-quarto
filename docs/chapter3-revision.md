# 第 3 章修订说明

本次按数学专业本科生的阅读背景重写第 3 章；基础结论给出证明，依赖更深测度论或复分析的内容明确标为进阶。

## 内容组织

1. 数学期望的由来与定义。
2. 期望的性质与计算。
3. 概率积分的极限定理。
4. 方差、矩与分布的数字摘要。
5. 概率不等式与矩估计。
6. 协方差、相关与线性预测。
7. 条件期望：从条件分布到信息。
8. 条件期望的应用：预测、方差分解与随机和。
9. 概率母函数与矩母函数。
10. 特征函数与分布的刻画。

前三节按所提供教材 PDF 页脚第 157–169 页中 3.2.2 节之前的结构编排。先从分赌注的历史问题和离散加权平均引入斯蒂尔茨积分，再从示性函数构造概率测度积分并证明两种定义等价。第二节讨论期望性质、分布积分和独立性。第三节证明单调收敛定理、Fatou 引理和控制收敛定理。章末设综合习题、提示与阅读建议。

## 数学与教学修订重点

- 区分有限期望、取无穷值的广义期望和正负部分同时发散；解释 Cauchy 分布的对称截断为什么不是期望。
- 从简单变量到非负积分再到正负部分，明确积分构造；单调收敛的证明不以一般期望线性为前提，避免循环论证。
- 给出收敛与积分交换条件、尖峰反例和不满足绝对可积性的二重积分反例。
- 补足 Jensen、Cauchy–Schwarz、Hölder、Minkowski 等证明，说明等号条件和所需矩条件。
- 用协方差矩阵、非线性依赖及最优线性预测，连接数字摘要与一般预测。
- 条件期望定义明确要求可积性；给定随机变量的条件期望按版本理解，避免对零概率事件直接相除。
- 提出不一定有界的已知因子时要求乘积可积；平方误差最优性限定在平方可积框架中。
- 一般条件期望存在性明确使用 Radon–Nikodym 定理，并标明这项基础定理的证明不在本科主线内。
- 随机和先验证可积性，再条件化；重试例题先证明期望有限再解递推式。
- 概率母函数在边界的求导使用单调收敛；Gamma 参数统一为形状–率约定。
- 特征函数反演补全 Dirichlet 积分的一致有界性与控制收敛论证；密度反演给出连续密度版本，不误称任意版本都逐点成立。
- 删除重复幻灯片标题、空白证明和对 PPT 页码的依赖。计算练习和反例穿插在正文中，章末另有十二道分层综合题及提示。

## 参考文献与核对来源

以下书籍用于核对标准定义、定理条件与主题组织。正文采用重新编排的中文叙述与推导；经典题型与配套例题不作为文献原文或逐页译文呈现。

- Rick Durrett, *Probability: Theory and Examples*, 5th ed., Cambridge University Press, 2019. DOI: [10.1017/9781108591034](https://doi.org/10.1017/9781108591034)。作者的[版本 5 目录及公开稿](https://sites.math.duke.edu/~rtd/PTE/pte.html)核对积分、期望、乘积测度、条件期望和特征函数的主题位置。公开稿与正式出版物不混用页码。
- David Williams, *Probability with Martingales*, Cambridge University Press, 1991. DOI: [10.1017/CBO9780511813658](https://doi.org/10.1017/CBO9780511813658)。[出版社目录](https://www.cambridge.org/highereducation/books/probability-with-martingales/B4CFCE0D08930FB46C6E93E775503926/contents/8A02DB85F38C85514F799807400C09DC)核对期望、条件期望及特征函数的章节。
- Patrick Billingsley, *Probability and Measure*, 3rd ed., John Wiley & Sons, 1995. ISBN 9780471007104。[WorldCat 书目记录](https://search.worldcat.org/title/probability-and-measure/oclc/30735805)核对作者、版次、年份与出版社；正文用于一般测度框架的进一步阅读。
- William Feller, *An Introduction to Probability Theory and Its Applications*, Vol. I, 3rd ed., Wiley, 1968. ISBN 9780471257080。[出版社书目及目录](https://www.wiley.com/en-gb/shop/general-introductory-statistics/an-introduction-to-probability-theory-and-its-applications-volume-1-3rd-edition-p-9780471257080)核对生成函数与复合分布等主题。

书目核对日期：2026-12-11。上述四条文献已加入 `references.bib`，章导读和进一步阅读部分使用仓库现有的引用机制。

## 维护与验证

章导读在 `chapter/P3.qmd`。第 3.1、3.2、3.3 节分别编辑 `chapter/P3/01.qmd`、`chapter/P3/02-properties.qmd`、`chapter/P3/02.qmd`。第 3.4–3.10 节保留 `03.qmd` 至 `09.qmd` 的原有 URL。`_quarto-html.yml` 决定网页顺序和编号。`pdf-merged/P3.qmd` 由脚本重新合并。

运行：

```sh
python3 scripts/build_pdf_sources.py
python3 -m unittest discover -s scripts -p 'test_*.py'
quarto render --profile html --to html
quarto render --profile pdf --to elegantbook-pdf
```

例题回归检查使用有限枚举和有理数积分，独立核对骰子条件预测、固定点数、依赖随机项数的反例、二项分布的均匀参数混合与三角形分布的全方差分解。它们辅助发现计算错误，不能代替对一般定理证明的数学审阅。
