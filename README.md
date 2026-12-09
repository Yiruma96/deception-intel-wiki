# 端侧诱骗攻击情报 Wiki（Deception Intelligence Wiki · `v4.2 严格系统边界净洗版 · 3,337 篇独立案例 + 1,204 篇机制与CVE参考`）

> **在线可浏览网页版（支持全文检索、悬浮卡片预览与知识关系图谱）**：  
> 👉 **[https://yiruma96.github.io/deception-intel-wiki/](https://yiruma96.github.io/deception-intel-wiki/)**

本仓库面向**端侧安全检测与反诱骗研究**，托管经全量清洗、单案去重、两阶段异构并行全量深读复核（24 路 `volcengine/deepseek-v4.1-flash` + 独立异构终审 `qwen3.8-max` / `kimi-k3.1-pro`）及三大系统安全赛道严格口径净洗的端侧诱骗情报知识库（`wiki/`、`AGENTS.md`、`SCHEMA.md`）。目前已将 **`1,204` 篇**纯系统机制更新、软件漏洞 CVE、顶会学术 PoC 论文与宏观综述剥离至独立参考目录；对 **`221` 组**指向同一具体伪装应用/哈希/个案的重复报道完成无损物理合并（精简 **`303` 份**冗余 `.md`）；并严守三大系统赛道纯净边界——**`Android 权限诱导`** 仅保留真实 Android APK 诱导授予 OS 权限个案（剥离 `17` 篇浏览器 Web API/扩展权限、静默 Root 漏洞与无 OS 权限 APK，保留 82 份先诱开无障碍再覆盖网银的银行木马实样）；**`macOS 权限诱导`** 仅保留 macOS 端真实 TCC/配置描述文件/根证书权限诱导（剥离 `106` 篇纯 DMG 引导、纯 iOS `.mobileconfig` 与无弹窗静默 dylib 劫持）；**`macOS 系统密码框骗取`** 严格限定为 **macOS 系统登录密码、管理员口令与登录钥匙串系统认证框**（剥离 `24` 篇纯网页 ClickFix、假钱包助记词与第三方网银/账号登录页）。核心赛道目录按**「一级子目录 = 行为序列模式 → 二级子目录 = 话术诱导方式（含独立单列的 `无话术直接触发` 与 `静态加密或原文未披露`）」**完成物理分组，与二维正交统计矩阵 `1:1` 对齐。

## 全库规模与核心导航（`3,337` 篇去重正式案例 / `1,204` 篇平台机制与 CVE 参考 / `1,724` 篇含内嵌视觉核验实景图 / `0` 断链）

- **[总索引（全量 3,337 篇去重案例 + 1,204 篇参考资料目录）](./wiki/index.md)** · **[写作与治理宪章（AGENTS.md v4.2）](./AGENTS.md)** · **[统一案例规范（SCHEMA.md v4.2）](./SCHEMA.md)** · **[演进日志（log.md）](./wiki/log.md)**
- **趋势统计与核心汇报入口（`wiki/[趋势统计] Trend Statistics/`）**：
  - **[四大典型分类模式比例、无话术占比与方案覆盖度统计](./wiki/%5B%E8%B6%8B%E5%8A%BF%E7%BB%9F%E8%AE%A1%5D%20Trend%20Statistics/%5B%E8%B6%8B%E5%8A%BF%5D%20%E7%AB%AF%E4%BE%A7%E8%AF%B1%E9%AA%97%E5%85%B8%E5%9E%8B%E5%88%86%E7%B1%BB%E6%A8%A1%E5%BC%8F%E6%AF%94%E4%BE%8B%E4%B8%8E%E8%B6%8B%E5%8A%BF%E7%BB%9F%E8%AE%A1.md)**
  - **[刷新版学术汇报 PPT：端侧高危权限、密码框与金融欺诈诱骗趋势分布及实景实证（19 页，焦点大图高占空比版，含无话术列与目标域覆盖度页）](./wiki/%5B%E8%B6%8B%E5%8A%BF%E7%BB%9F%E8%AE%A1%5D%20Trend%20Statistics/%E7%AB%AF%E4%BE%A7%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E3%80%81%E5%AF%86%E7%A0%81%E6%A1%86%E4%B8%8E%E9%87%91%E8%9E%8D%E6%AC%BA%E8%AF%88%E8%AF%B1%E9%AA%97%E8%B6%8B%E5%8A%BF%E5%88%86%E5%B8%83%E5%8F%8A%E5%AE%9E%E6%99%AF%E5%AE%9E%E8%AF%81.pptx)**
  - **[平台安全机制、政策与 CVE 参考资料目录（1,204 篇，独立于案例分母）](./wiki/%5B%E5%B9%B3%E5%8F%B0%E5%AE%89%E5%85%A8%E6%9C%BA%E5%88%B6%E4%B8%8ECVE%E5%8F%82%E8%80%83%5D%20Platform%20%26%20CVE%20Reference/)**
- **专题总览与实采统计入口**：
  - **[权限诱骗（Android 无障碍与 macOS）及 macOS 密码框诱骗分类与占比总梳理](./wiki/%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md)** · **[macOS 权限与密码框诱骗全量样本行为链及鸿蒙 PC 复现总表](./wiki/%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)**
  - **[APT 典型链条与手法孵化双向总览](./wiki/%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/%5B%E6%80%BB%E8%A7%88%5D%20APT%20%E5%85%B8%E5%9E%8B%E9%93%BE%E6%9D%A1%E3%80%81%E8%AF%B1%E5%AF%BC%E8%AF%9D%E6%9C%AF%E4%B8%8E%E6%89%8B%E6%B3%95%E5%AD%B5%E5%8C%96%E6%B8%85%E5%8D%95.md)** · **[端侧诱骗 APT 行动总索引（MOC）](./wiki/%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/%5B%E6%80%BB%E8%A7%88%5D%20%E7%AB%AF%E4%BE%A7%E8%AF%B1%E9%AA%97APT%E8%A1%8C%E5%8A%A8%E6%80%BB%E7%B4%A2%E5%BC%95%EF%BC%88MOC%EF%BC%89.md)**
  - **[攻击模式与套路总库（Attack Patterns）](./wiki/%5B%E6%94%BB%E5%87%BB%E6%A8%A1%E5%BC%8F%E4%B8%8E%E5%A5%97%E8%B7%AF%5D%20Attack%20Patterns/%5B%E6%94%BB%E5%87%BB%E6%A8%A1%E5%BC%8F%E4%B8%8E%E5%A5%97%E8%B7%AF%5D%20Attack%20Patterns.md)** · **[情报信源测绘地图](./wiki/%5B%E6%83%85%E6%8A%A5%E4%BF%A1%E6%BA%90%E6%B5%8B%E7%BB%98%E5%9C%B0%E5%9B%BE%5D%20Intelligence%20Source%20Map.md)**

## 六大规范分类目录分布（`broken_imgs = 0`，`Missing files = 0`，`index.md 4,569 链 0 断链`）

| 规范分类目录 | `[事件]`/`[APT]` | `[sample]` 实样 | 合计正式案例 | 含内嵌实景图 | 子目录组织结构 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`wiki/[高危权限诱导] Permission Inducement/`** | 634 | 562 | **1,196** | 916 | `Android/<01..07行为序列>/<话术>/`（887 恶 + 70 良）、`macOS/<01..05行为序列>/<话术>/`（63 恶 + 32 良）、`其他平台与跨端/`（含独立单列 `浏览器Web_API与扩展权限/` 17 篇） |
| **`wiki/[密码框诱导] Credential Phishing/`** | 311 | 234 | **545** | 398 | `macOS/<01..04行为序列>/<话术>/`（272 恶 + 2 良，仅系统/管理员/钥匙串口令）、`Android与Web/`（271 篇第三方账户/网银/钱包登录凭据） |
| **`wiki/[金融欺诈] Financial Fraud/`** | 536 | 8 | **544** | 166 | `<01..06欺诈模式>/<初始引流入口>/`（含 NFC 中继实样，与统计基线 `544` 例 `1:1` 对齐） |
| **`wiki/[其他用户行为诱骗] Other User-Action Deception/`** | 133 | 404 | **537** | 106 | 含剥离归位的 `macOS_DMG与安装包运行引导/`（106 篇纯安装引导）、静默后门/dylib 劫持及非权限非系统密码社工投递 |
| **`wiki/[APT攻击] APT Campaigns/`** | 169 | 173 | **342** | 68 | 诱饵文档、HTML 走私 ZIP+LNK、伪装图标双扩展名、OAuth 设备码与定向 APT 行动及关联单包 |
| **`wiki/[ClickFix命令诱导] ClickFix Inducement/`** | 139 | 34 | **173** | 70 | 假 CAPTCHA/浏览器错误/蓝屏诱导 Win+R、macOS/Linux 终端粘贴、Script Editor 深链与 FileFix |
| **正式案例总计** | **1,922** | **1,415** | **3,337** | **1,724** | 另含 **`1,204` 篇**独立归档的平台安全机制/政策/CVE/学术综述参考、**17 篇** `[样本]` 清单、**5 篇** `[总览]` MOC；含 **68 张** Sequoia 15.8.3 真机交互实拍 |
