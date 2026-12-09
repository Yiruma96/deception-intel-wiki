# 端侧诱骗攻击情报 Wiki（Deception Intelligence Wiki · `v4.1 二维两级目录版 · 3,540 篇独立案例 + 1,001 篇机制与CVE参考`）

> **在线可浏览网页版（支持全文检索、悬浮卡片预览与知识关系图谱）**：  
> 👉 **[https://yiruma96.github.io/deception-intel-wiki/](https://yiruma96.github.io/deception-intel-wiki/)**

本仓库面向**端侧安全检测与反诱骗研究**，托管经全量清洗、单案去重、溯源与多模态实景核验的端侧诱骗情报知识库（`wiki/`、`AGENTS.md`、`SCHEMA.md`）。自 **v4.1** 起采用统一纯净的分阶段多模态结构，并已将 **`1,001` 篇**纯系统机制更新、软件漏洞 CVE、安全公告与宏观综述剥离至独立参考目录；对 **`221` 组**指向同一具体伪装应用/哈希/个案的重复报道完成无损物理合并（精简 **`303` 份**冗余 `.md`），同时坚守**「单篇单一诱骗话术」**原则、绝不按家族或大类合并。为方便按研究维度直接翻阅，核心赛道目录已按**「一级子目录 = 行为序列模式 → 二级子目录 = 话术诱导方式（含独立单列的 `无话术直接触发` 与 `静态加密或原文未披露`）」**完成物理分组，与二维正交统计矩阵 `1:1` 对齐。

## 全库规模与核心导航（`3,540` 篇去重正式案例 / `1,001` 篇平台机制与 CVE 参考 / `1,773` 篇含内嵌视觉核验实景图 / `0` 断链）

- **[总索引（全量 3,540 篇去重案例 + 1,001 篇参考资料目录）](./wiki/index.md)** · **[写作与治理宪章（AGENTS.md v4.1）](./AGENTS.md)** · **[统一案例规范（SCHEMA.md v4.1）](./SCHEMA.md)** · **[演进日志（log.md）](./wiki/log.md)**
- **趋势统计与核心汇报入口（`wiki/[趋势统计] Trend Statistics/`）**：
  - **[四大典型分类模式比例、无话术占比与方案覆盖度统计](./wiki/%5B%E8%B6%8B%E5%8A%BF%E7%BB%9F%E8%AE%A1%5D%20Trend%20Statistics/%5B%E8%B6%8B%E5%8A%BF%5D%20%E7%AB%AF%E4%BE%A7%E8%AF%B1%E9%AA%97%E5%85%B8%E5%9E%8B%E5%88%86%E7%B1%BB%E6%A8%A1%E5%BC%8F%E6%AF%94%E4%BE%8B%E4%B8%8E%E8%B6%8B%E5%8A%BF%E7%BB%9F%E8%AE%A1.md)**
  - **[刷新版学术汇报 PPT：端侧高危权限、密码框与金融欺诈诱骗趋势分布及实景实证（20 页，含无话术列与方案覆盖度页）](./wiki/%5B%E8%B6%8B%E5%8A%BF%E7%BB%9F%E8%AE%A1%5D%20Trend%20Statistics/%E7%AB%AF%E4%BE%A7%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E3%80%81%E5%AF%86%E7%A0%81%E6%A1%86%E4%B8%8E%E9%87%91%E8%9E%8D%E6%AC%BA%E8%AF%88%E8%AF%B1%E9%AA%97%E8%B6%8B%E5%8A%BF%E5%88%86%E5%B8%83%E5%8F%8A%E5%AE%9E%E6%99%AF%E5%AE%9E%E8%AF%81.pptx)**
  - **[平台安全机制、政策与 CVE 参考资料目录（1,001 篇，独立于案例分母）](./wiki/%5B%E5%B9%B3%E5%8F%B0%E5%AE%89%E5%85%A8%E6%9C%BA%E5%88%B6%E4%B8%8ECVE%E5%8F%82%E8%80%83%5D%20Platform%20%26%20CVE%20Reference/)**
- **专题总览与实采统计入口**：
  - **[权限诱骗（Android 无障碍与 macOS）及 macOS 密码框诱骗分类与占比总梳理](./wiki/%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md)** · **[macOS 权限与密码框诱骗全量样本行为链及鸿蒙 PC 复现总表](./wiki/%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)**
  - **[APT 典型链条与手法孵化双向总览](./wiki/%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/%5B%E6%80%BB%E8%A7%88%5D%20APT%20%E5%85%B8%E5%9E%8B%E9%93%BE%E6%9D%A1%E3%80%81%E8%AF%B1%E5%AF%BC%E8%AF%9D%E6%9C%AF%E4%B8%8E%E6%89%8B%E6%B3%95%E5%AD%B5%E5%8C%96%E6%B8%85%E5%8D%95.md)** · **[端侧诱骗 APT 行动总索引（MOC）](./wiki/%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/%5B%E6%80%BB%E8%A7%88%5D%20%E7%AB%AF%E4%BE%A7%E8%AF%B1%E9%AA%97APT%E8%A1%8C%E5%8A%A8%E6%80%BB%E7%B4%A2%E5%BC%95%EF%BC%88MOC%EF%BC%89.md)**
  - **[攻击模式与套路总库（Attack Patterns）](./wiki/%5B%E6%94%BB%E5%87%BB%E6%A8%A1%E5%BC%8F%E4%B8%8E%E5%A5%97%E8%B7%AF%5D%20Attack%20Patterns/%5B%E6%94%BB%E5%87%BB%E6%A8%A1%E5%BC%8F%E4%B8%8E%E5%A5%97%E8%B7%AF%5D%20Attack%20Patterns.md)** · **[情报信源测绘地图](./wiki/%5B%E6%83%85%E6%8A%A5%E4%BF%A1%E6%BA%90%E6%B5%8B%E7%BB%98%E5%9C%B0%E5%9B%BE%5D%20Intelligence%20Source%20Map.md)**

## 六大规范分类目录分布（`broken_imgs = 0`，`Missing files = 0`，`index.md 4,569 链 0 断链`）

| 规范分类目录 | `[事件]`/`[APT]` | `[sample]` 实样 | 合计正式案例 | 含内嵌实景图 | 子目录组织结构 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`wiki/[高危权限诱导] Permission Inducement/`** | 963 | 493 | **1,456** | 941 | `Android/<行为序列>/<话术>/`（881 恶 + 70 良）、`macOS/<行为序列>/<话术>/`（76 恶 + 32 良）、`其他平台与跨端/` |
| **`wiki/[密码框诱导] Credential Phishing/`** | 439 | 322 | **761** | 535 | `macOS/<行为序列>/<话术>/`（298 恶 + 2 良）、`Android与Web/` |
| **`wiki/[金融欺诈] Financial Fraud/`** | 407 | 0 | **407** | 119 | `<六大欺诈模式>/<初始引流入口>/`（与统计基线 `407` 例 `1:1` 精确对齐） |
| **`wiki/[其他用户行为诱骗] Other User-Action Deception/`** | 92 | 394 | **486** | 83 | 含从权限目录剥离归位的 `macOS_DMG与安装包运行引导/`（137 篇纯安装引导）及非权限非密码框社工投递 |
| **`wiki/[APT攻击] APT Campaigns/`** | 129 | 173 | **302** | 43 | 诱饵文档、HTML 走私 ZIP+LNK、伪装图标双扩展名与启用宏横幅等定向 APT 行动与关联单包 |
| **`wiki/[ClickFix命令诱导] ClickFix Inducement/`** | 95 | 33 | **128** | 52 | 假 CAPTCHA/浏览器错误/蓝屏诱导 Win+R、macOS/Linux 终端粘贴与 FileFix/TerminalFix |
| **正式案例总计** | **2,125** | **1,415** | **3,540** | **1,773** | 另含 **`1,001` 篇**独立归档的平台安全机制/政策/CVE 参考、**17 篇** `[样本]` 清单、**5 篇** `[总览]` MOC；含 **68 张** Sequoia 15.8.3 真机交互实拍 |
