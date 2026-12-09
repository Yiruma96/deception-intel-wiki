# [事件] 高仿MSI Afterburner与CPU-Z硬件工具下载站诱导玩家运行窃密与挖矿安装包案

* **攻击类型**：品牌仿冒钓鱼与恶意广告（Malvertising）诱导执行 · 捆绑式窃密木马与无文件后台挖矿
* **活跃时间与地区**：2022 年 9 月–11 月（Cyble 披露，约 3 个月内监测到约 50 个仿冒 MSI Afterburner 钓鱼站，11 月 2 日单日新增峰值 14 个）及 2023 年 11 月（ThreatDown 披露克隆硬件门户分发 CPU-Z 恶意广告）· 全球游戏玩家与高性能 PC 用户
* **涉事软件与样本**：
  * **仿冒目标**：MSI Afterburner（显卡超频工具）、WindowsReport.com（PC 资讯门户，内嵌 CPU-Z 下载页；同基础设施亦波及 Notepad++、Citrix、VNC Viewer）
  * **恶意家族**：XMR Miner（门罗币挖矿程序）、RedLine Stealer、FakeBat（数字签名 MSIX 加载器）
  * **代表性样本与哈希**：`MSIAfterburnerSetup.msi`（SHA-256: `2279b8cf7a2b1fa13f1832b4dc0331bd9f971240f38b0fbd694ed6aec093bb8d`）、`browser_assistant.exe`（SHA-256: `00e154eed00b71c0d11bd2caeb64fa2efcbb10524b797c076895752affa0f46c`）、`CPU-Z-x86.msix`（主要样本 SHA-256 含 `55d3ed51c3d8f56ab305a40936b446f761021abfc55e5cc8234c98a2c93e99e1`）
  * **代表性域名与 C2**：钓鱼/广告域名 `git[.]git[.]skblxin[.]matrizauto[.]net`、`corporatecomf[.]online`、`workspace-app[.]online`、`thecoopmodel[.]com`；C2 `45[.]87[.]0[.]89`、`11234jkhfkujhs[.]site`、`94[.]131[.]111[.]240`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. **MSI Afterburner 分支（2022 年）**：攻击者批量搭建约 50 个高仿官方下载站，借助钓鱼邮件与在线广告向游戏玩家及高性能显卡用户扩散链接。
  2. **CPU-Z 恶意广告分支（2023 年）**：攻击者利用冒用或被盗的广告主身份在 Google 投放 CPU-Z 搜索广告，并在落地域名 `corporatecomf[.]online` 部署流量伪装（Cloaking），仅对符合条件的目标访客放行跳转，非目标访客则展示普通博客页以规避审查。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Google 搜索广告以广告主名称 `Scott Cooper` 面向检索 CPU-Z 的 Windows 用户进行硬件工具下载推广；非目标流量点击广告后仅呈现常规资讯博客文章。

![阶段 1 实景（报告原图）：2022 年 9 月至 11 月针对 MSI Afterburner 的约 50 个仿冒钓鱼站搭建时间线](../../assets/report_screenshots/p1_perm/cyble-com-d29fcf2803_f6be5f03.png)

#### 阶段 2：诱导进入与下载

* **行为序列与强迫交互**：
  1. MSI Afterburner 受害者访问高仿官网（如 `git[.]git[.]skblxin[.]matrizauto[.]net`），点击页面醒目的下载按钮获取捆绑恶意载荷的 `MSIAfterburnerSetup.msi`。
  2. CPU-Z 受害者经 HTTP 302 重定向至高仿 `WindowsReport.com` 的 `workspace-app[.]online`，误信其为知名科技门户提供的工具页，点击下载数字签名的 `CPU-Z-x86.msix`。
* **真实诱骗原话 / 界面文案**：

> **【高仿 MSI Afterburner 下载页界面文案】**
> * 浏览器标签：`"MSI Afterburner – Download"`（MSI Afterburner – 下载）
> * 页面主标题与按钮：`"MSI AFTERBURNER"` / `"Download Afterburner>"`（下载 Afterburner）
>
> **【原文转述话术】**
> * `workspace-app[.]online` 完整复刻正版资讯站 `WindowsReport.com` 的图文排版与 CPU-Z 下载入口，仅地址栏域名存在差异。

![阶段 2 实景（报告原图）：托管于 git.git.skblxin.matrizauto.net 的高仿 MSI Afterburner 钓鱼下载页](../../assets/report_screenshots/p1_perm/cyble-com-d29fcf2803_a2ffe01d.png)

#### 阶段 3：端内安装交互与隐蔽加载

* **行为序列与强迫交互**：
  1. 双击 `MSIAfterburnerSetup.msi` 后，`install.exe` 呈现正常的 MSI Afterburner 安装向导以稳住用户，同时在后台向 `%ProgramFiles%` 释放并执行 PyInstaller 封装的加载器 `browser_assistant.exe`（包内亦捆绑含 RedLine Stealer 的 `comp.cab`）。
  2. 双击 `CPU-Z-x86.msix` 时，攻击者借助有效数字签名降低系统与安全软件警觉，并在安装过程中静默触发 FakeBat 加载链路。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * MSI Afterburner 恶意安装包同步调用内置正版安装向导界面维持正常安装体验；CPU-Z 载荷依托带数字签名的 MSIX 安装界面获取用户放行。

#### 阶段 4：窃密、后台挖矿与资源收割

* **行为序列与强迫交互**：
  1. **隐蔽挖矿与环境上报**：`browser_assistant.exe` 经多阶段内存解码拉取托管于 GitHub 的编码载荷，并无文件注入 `explorer.exe` 启动门罗币挖矿；同时采集主机名、用户名、CPU/GPU 型号等配置回传至 C2 接口。
  2. **凭据窃取**：两条链路最终均部署 RedLine Stealer，完成浏览器凭据与系统敏感信息的后台窃取及回传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高阶战术归类**：核心链路集中于**初始访问与用户执行**（品牌仿冒/恶意广告结合可信安装向导）、**防御规避**（流量 Cloaking、数字签名滥用与内存注入）及**凭据窃取/资源劫持**。
* **双轨伪装与无文件注入架构**：MSI Afterburner 样本将正版安装程序与恶意载荷打包封装，利用 PyInstaller 加载器在临时目录释放编译模块，经多层解码将挖矿载荷直接注入合法系统进程 `explorer.exe` 运行，避免核心挖矿程序落地磁盘；同时内置空闲触发与特定监控进程出现时自动暂停挖矿、清空显存的隐匿机制。
* **模块化签名加载器架构**：CPU-Z 样本采用经数字签名的 MSIX 封装 FakeBat 加载器，通过解耦的脚本阶段动态拉取远端 RedLine Stealer，便于攻击者在不更换入口形态的情况下快速切换下游载荷与 C2。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fake MSI Afterburner Sites Delivering Coin-Miner - Cyble](https://cyble.com/blog/fake-msi-afterburner-sites-delivering-coin-miner)
  * [Malvertiser copies PC news site to deliver infostealer | ThreatDown](https://www.threatdown.com/blog/malvertiser-copies-pc-news-site-to-deliver-infostealer)
