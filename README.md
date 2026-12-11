# 端侧诱骗攻击情报 Wiki（Deception Intelligence Wiki · `检测场景对齐与二维全维度实景版 · 3,339 篇独立案例 + 1,214 篇机制与CVE参考`）

> **在线可浏览网页版（支持全文检索、悬浮卡片预览与知识关系图谱）**：  
> 👉 **[https://yiruma96.github.io/deception-intel-wiki/](https://yiruma96.github.io/deception-intel-wiki/)**

本仓库面向**端侧安全检测与反诱骗研究**，托管经全量清洗、单案去重、两阶段异构大模型逐篇精读复核及二次逐案自检净洗的端侧诱骗情报知识库（`wiki/`、`AGENTS.md`、`SCHEMA.md`）。目前已将 **`1,214` 篇**纯系统机制更新、软件漏洞 CVE、顶会学术 PoC 与宏观综述剥离至独立参考目录；并严格对齐端侧事中检测边界——**`Android 高危权限诱导`** 严格聚焦必进系统**无障碍服务设置页**的 APK 实例（**`661`** 恶 + **`70`** 良性对照）；**`macOS 高危权限诱导`** 严格聚焦必进 `System Settings` 手动开启的设置级高危权限（**`32`** 恶 + **`32`** 良性对照）；**`macOS 系统密码框诱导`** 严格限定为**非系统进程（应用或脚本）自绘制 GUI 弹窗套取用户明文系统/开机口令**（**`216`** 恶 + **`2`** 良性对照，操作系统原生真 `SecurityAgent` 提权框与纯终端命令行已彻底剥离）。三大核心分类目录均按**「一级子目录 = 交互行为序列 → 二级子目录 = 诱导话术风险度」**两级物理分组，与二维正交可检性矩阵（`● / ◐ / ○`）及全维度实景图鉴 `1:1` 对齐。

## 全库规模与核心导航（`3,339` 篇去重正式案例 / `1,214` 篇平台机制与 CVE 参考 / `1,720` 篇含内嵌视觉核验实景图 / `0` 断链）

- **[总索引（全量 3,339 篇去重案例 + 1,214 篇参考资料目录）](./wiki/index.md)** · **[写作与治理宪章（AGENTS.md）](./AGENTS.md)** · **[统一案例规范（SCHEMA.md）](./SCHEMA.md)** · **[演进日志（log.md）](./wiki/log.md)**
- **趋势统计、全维度实景图鉴与核心汇报入口（`wiki/[趋势统计] Trend Statistics/`）**：
  - **[【核心专题】高危权限诱导与自绘系统密码框：5×4 / 4×4 纯二值可检性矩阵（含右下角意图错位双比例）与全维度范例截图图鉴](./wiki/%5B%E8%B6%8B%E5%8A%BF%E7%BB%9F%E8%AE%A1%5D%20Trend%20Statistics/%5B%E4%B8%93%E9%A2%98%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E4%B8%8E%E8%87%AA%E7%BB%98%E5%AF%86%E7%A0%81%E6%A1%86%E4%BA%8C%E7%BB%B4%E6%AF%94%E4%BE%8B%E3%80%81%E5%8F%AF%E6%A3%80%E6%80%A7%E7%9F%A9%E9%98%B5%E4%B8%8E%E5%85%A8%E7%BB%B4%E5%BA%A6%E8%8C%83%E4%BE%8B%E5%9B%BE%E9%89%B4.md)**
  - **[【核心专题】高危权限诱导与自绘系统密码框：5×4 / 4×4 纯二值可检性矩阵（含右下角意图错位双比例）与全维度范例截图图鉴](./wiki/%5B%E8%B6%8B%E5%8A%BF%E7%BB%9F%E8%AE%A1%5D%20Trend%20Statistics/%5B%E4%B8%93%E9%A2%98%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E4%B8%8E%E8%87%AA%E7%BB%98%E5%AF%86%E7%A0%81%E6%A1%86%E4%BA%8C%E7%BB%B4%E6%AF%94%E4%BE%8B%E3%80%81%E5%8F%AF%E6%A3%80%E6%80%A7%E7%9F%A9%E9%98%B5%E4%B8%8E%E5%85%A8%E7%BB%B4%E5%BA%A6%E8%8C%83%E4%BE%8B%E5%9B%BE%E9%89%B4.md)**
  - **[四大典型分类二维正交比例、逐格可检性（●/◐/○）与全维度（30 项）案例实景截图总表](./wiki/%5B%E8%B6%8B%E5%8A%BF%E7%BB%9F%E8%AE%A1%5D%20Trend%20Statistics/%5B%E8%B6%8B%E5%8A%BF%5D%20%E7%AB%AF%E4%BE%A7%E8%AF%B1%E9%AA%97%E5%85%B8%E5%9E%8B%E5%88%86%E7%B1%BB%E6%A8%A1%E5%BC%8F%E6%AF%94%E4%BE%8B%E4%B8%8E%E8%B6%8B%E5%8A%BF%E7%BB%9F%E8%AE%A1.md)**
  - **[华为红学术汇报 PPT：端侧高危权限、密码框与金融欺诈诱骗趋势分布及全维度实景实证（20 页，覆盖全部行为序列与诱导话术维度实拍大图）](./wiki/%5B%E8%B6%8B%E5%8A%BF%E7%BB%9F%E8%AE%A1%5D%20Trend%20Statistics/%E7%AB%AF%E4%BE%A7%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E3%80%81%E5%AF%86%E7%A0%81%E6%A1%86%E4%B8%8E%E9%87%91%E8%9E%8D%E6%AC%BA%E8%AF%88%E8%AF%B1%E9%AA%97%E8%B6%8B%E5%8A%BF%E5%88%86%E5%B8%83%E5%8F%8A%E5%AE%9E%E6%99%AF%E5%AE%9E%E8%AF%81.pptx)**
  - **[平台安全机制、政策与 CVE 参考资料目录（1,214 篇，独立于案例分母）](./wiki/%5B%E5%B9%B3%E5%8F%B0%E5%AE%89%E5%85%A8%E6%9C%BA%E5%88%B6%E4%B8%8ECVE%E5%8F%82%E8%80%83%5D%20Platform%20%26%20CVE%20Reference/)**
- **专题总览与实采统计入口**：
  - **[权限诱骗（Android 无障碍与 macOS）及 macOS 密码框诱骗分类与占比总梳理](./wiki/%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md)** · **[macOS 权限与密码框诱骗全量样本行为链及鸿蒙 PC 复现总表](./wiki/%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)**
  - **[APT 典型链条与手法孵化双向总览](./wiki/%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/%5B%E6%80%BB%E8%A7%88%5D%20APT%20%E5%85%B8%E5%9E%8B%E9%93%BE%E6%9D%A1%E3%80%81%E8%AF%B1%E5%AF%BC%E8%AF%9D%E6%9C%AF%E4%B8%8E%E6%89%8B%E6%B3%95%E5%AD%B5%E5%8C%96%E6%B8%85%E5%8D%95.md)** · **[端侧诱骗 APT 行动总索引（MOC）](./wiki/%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/%5B%E6%80%BB%E8%A7%88%5D%20%E7%AB%AF%E4%BE%A7%E8%AF%B1%E9%AA%97APT%E8%A1%8C%E5%8A%A8%E6%80%BB%E7%B4%A2%E5%BC%95%EF%BC%88MOC%EF%BC%89.md)**
  - **[攻击模式与套路总库（Attack Patterns）](./wiki/%5B%E6%94%BB%E5%87%BB%E6%A8%A1%E5%BC%8F%E4%B8%8E%E5%A5%97%E8%B7%AF%5D%20Attack%20Patterns/%5B%E6%94%BB%E5%87%BB%E6%A8%A1%E5%BC%8F%E4%B8%8E%E5%A5%97%E8%B7%AF%5D%20Attack%20Patterns.md)** · **[情报信源测绘地图](./wiki/%5B%E6%83%85%E6%8A%A5%E4%BF%A1%E6%BA%90%E6%B5%8B%E7%BB%98%E5%9C%B0%E5%9B%BE%5D%20Intelligence%20Source%20Map.md)**

## 六大规范分类目录分布（`broken_imgs = 0`，`Missing files = 0`，`0 断链`）

| 规范分类目录 | `[事件]`/`[APT]` | `[sample]` 实样 | 合计正式案例 | 含内嵌实景图 | 子目录组织结构 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`wiki/[高危权限诱导] Permission Inducement/`** | 619 | 560 | **1179** | 901 | `Android/<01..08行为序列>/<话术>/`（661 恶 + 70 良，纯无障碍设置）、`macOS/<01..08行为序列>/<话术>/`（32 恶 + 32 良，纯设置级高危权限）、`其他平台与跨端/`（含非无障碍普通权限与原地小弹窗） |
| **`wiki/[密码框诱导] Credential Phishing/`** | 288 | 205 | **493** | 358 | `macOS/<01..05行为序列>/<话术>/`（216 恶 + 2 良，严格限定非系统应用/脚本自绘 GUI 系统密码窗）、`Android与Web/`（275 篇第三方账户/网银/钱包登录凭据） |
| **`wiki/[金融欺诈] Financial Fraud/`** | 536 | 8 | **544** | 166 | `<01..06欺诈模式>/<初始引流入口>/`（含 NFC 中继实样，与统计基线 `544` 例 `1:1` 对齐） |
| **`wiki/[其他用户行为诱骗] Other User-Action Deception/`** | 172 | 435 | **607** | 157 | 含剥离归位的 `macOS_DMG与安装包运行引导/`、`macOS_系统原生提权与安装包引导/`（真 SecurityAgent 提权）、`macOS_终端命令行脚本诱骗/` 及非权限社工投递 |
| **`wiki/[APT攻击] APT Campaigns/`** | 170 | 173 | **343** | 68 | 诱饵文档、HTML 走私 ZIP+LNK、伪装图标双扩展名、OAuth 设备码与定向 APT 行动及关联单包 |
| **`wiki/[ClickFix命令诱导] ClickFix Inducement/`** | 139 | 34 | **173** | 70 | 假 CAPTCHA/浏览器错误/蓝屏诱导 Win+R、macOS/Linux 终端粘贴、Script Editor 深链与 FileFix |
| **正式案例总计** | **1,924** | **1,415** | **3,339** | **1,720** | 另含 **`1,214` 篇**独立归档的平台安全机制/政策/CVE/学术综述参考、**17 篇** `[样本]` 清单、**5 篇** `[总览]` MOC；含 **68 张** Sequoia 15.8.3 真机交互实拍 |
