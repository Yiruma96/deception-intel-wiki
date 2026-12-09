# [事件] Scarlet Goldfinch攻陷正规网站诱导执行代码与axios主流npm包被盗号自动更新投毒开发者Mac双链剖析案

* **攻击类型**：被攻陷站点交互诱骗执行（Fake CAPTCHA / 伪安装复制粘贴执行）与开源供应链账号接管投毒
* **活跃时间与地区**：2026 年 3 月 30 日（`axios` npm 维护账号接管）至 2026 年 4–5 月（Red Canary 2026 年 5 月 26 日发布 4 月份 Top 10 威胁月报） · 全球企业与开发者终端（覆盖 macOS 与 Windows） · 按唯一客户环境检出率排序，`ClearFake` 位列第 1、`Atomic Stealer` 并列第 2、`MacSync Stealer` 位列第 4、`Scarlet Goldfinch` 位列第 5、`ACR Stealer` 并列第 6、`KongTuke` 位列第 8、`Axios npm compromise` 与 `NetSupport Manager` 并列第 9
* **涉事软件与样本**：
  * 网页诱骗分发集群：`Scarlet Goldfinch`、`ClearFake`（含仿冒 Claude Code GitLab 站点 `claude-desktop[.]gitlab[.]io`）、`KongTuke`（利用被攻陷 WordPress 站点的流量分发系统）
  * 恶意信息窃取与远控载荷：`MacSync Stealer`（macOS 信息窃密木马）、`Atomic Stealer`（macOS 信息窃密木马）、`ACR Stealer` / `Amatera`（C++ 编写的 MaaS 信息窃密木马，关联 C2 域名 `cw.compactedtightness[.]cfd`）、`NetSupport Manager`
  * 供应链投毒组件：npm 官方热门 HTTP 库 `axios`（账号接管后经自动更新扩散的两个恶意版本）
  * 注：原文未披露相关样本的 SHA-256/MD5 哈希与签名证书。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前端被攻陷站点引流与后端包管理供应链同步设伏

* **行为序列与强迫交互**：
  1. **链路 A（被攻陷合法站点界面诱骗）**：`Scarlet Goldfinch`、`ClearFake` 与 `KongTuke` 攻陷正规商业站点或 WordPress 网站并注入恶意 JavaScript，或搭建高仿开发工具页面（如 2026 年 4 月 `ClearFake` 活动使用的仿冒 Claude Code GitLab 页面 `claude-desktop[.]gitlab[.]io`），拦截自然访问流量。
  2. **链路 B（主流 npm 包账号接管投毒）**：2026 年 3 月 30 日，攻击者接管广泛使用的 npm 包 `axios` 维护者账号并发布两个恶意版本，借由上游生态的常规自动化依赖更新机制向开发者终端与构建环境扩散。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `ClearFake` 通过注入被攻陷网站的脚本弹出伪造的人机验证（fake CAPTCHA）界面，或在仿冒 Claude Code 页面中以“安装 Claude Code”为由展示操作指引，诱导用户执行恶意复制粘贴步骤；`Scarlet Goldfinch` 同样依托被攻陷网站诱骗访问者执行恶意代码。

#### 阶段 2：诱导手动粘贴执行或触发自动化依赖拉取

* **行为序列与强迫交互**：
  1. 在网页诱骗分支中，受害者受伪人机验证或伪安装引导驱使，手动复制攻击者预置的恶意指令并在本机执行（paste-and-run），绕过传统下载拦截直接启动载荷加载流程。
  2. 在开发者供应链分支中，前端/全栈开发者的终端或自动化构建流水线在拉取依赖更新时，直接获取并执行被篡改的 `axios` 恶意版本，无需额外社工交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：内存加载与高信任上下文载荷落地

* **行为序列与强迫交互**：
  1. 在 macOS 终端上，信息窃密家族（如排名靠前的 `MacSync Stealer` 与 `Atomic Stealer`）直接运行于用户会话上下文中，瞄准浏览器存储数据、本地敏感文件与系统钥匙串。
  2. 在 Windows 端的典型 `ClearFake` 投放案例中，攻击者将 `ACR Stealer` 封装于 Go 语言反射加载器，借助系统工具 `rundll32.exe` 从远端网络共享加载恶意 DLL 并在内存中执行主模块，规避落地文件扫描。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：凭证、钥匙串与金融资产窃取及远控扩展

* **行为序列与强迫交互**：
  1. macOS 端窃密载荷（`MacSync Stealer`、`Atomic Stealer`）集中收割浏览器凭据、支付卡信息、macOS 钥匙串（Keychain）数据及加密货币钱包。
  2. 跨平台/Windows 端载荷（`ACR Stealer`、`NetSupport Manager` 等）同步执行环境侦察、键盘记录、反分析检测，向远端 C2 回传数据并可按需拉取后续载荷或维持远程控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **反射式加载与系统白利用**：在 2026 年 4 月监测到的 `ACR Stealer` 投放链中，恶意主模块被封装在 Go 编写的反射加载器内，通过调用合法系统程序 `rundll32.exe` 从远端共享路径载入 DLL 并在内存中直接解码运行。
* **无参进程外连特征**：主模块驻留内存后，借助不带命令行参数的 `rundll32.exe` 进程主动建立对外 C2 通信（如连接 `cw.compactedtightness[.]cfd`），同时内置反分析检测、主机侦察与二阶段载荷下载能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Intelligence Insights May 2026: MacSync Stealer, Scarlet Goldfinch Compromised-Site Lures & Axios npm Compromise - Red Canary](https://redcanary.com/blog/threat-intelligence/intelligence-insights-may-2026)
