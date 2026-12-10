# [事件] ShadowVault窃密木马借恶意推广与开发者签名伪装实用工具骗取系统密码案

* **攻击类型**：恶意软件即服务（MaaS）伪装投递 · 代码签名滥用与权限诱导 · 本地凭据与加密资产窃取
* **活跃时间与地区**：2023 年 6 月现身俄语暗网论坛（XSS 论坛）、2023 年 7 月由 Guardz 披露 · 面向全球 macOS 个人与企业用户；按月租售标价 500 美元/月，同期黑产论坛亦出现高达 50,000 美元悬赏定制 macOS 窃密程序的活跃需求。
* **涉事软件与样本**：恶意家族 `ShadowVault`（macOS 信息窃取木马，支持 `.pkg` / `.dmg` 安装包形态及自定义应用图标）；开发者额外收费提供附带合法 Apple Developer 签名的定制构建；原报告聚焦暗网售卖与功能披露，未公布公开样本 SHA-256 哈希、特定包名或固定 C2 域名。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：暗网定制构建与合法开发者签名伪装

* **行为序列与强迫交互**：
  1. 威胁行为者在暗网 XSS 论坛以 MaaS 模式租售 ShadowVault，支持买家按目标场景自由定制应用图标并封装为 `.dmg` 或 `.pkg` 安装载体。
  2. 买家可支付额外费用获取附带有效 Apple 开发者签名的构建版本，使其在视觉外观与签名校验层面均高度仿冒正规 macOS 实用软件，降低下载与安装环节的安全告警与用户戒心。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的网页引流话术（暗网黑产售卖清单标明提供 `"Custom icon"` 与 `"Signature of the build with the signature of the Apple developer (additional fee)"` 定制伪装服务）。

![阶段 1 实景（报告原图）：Guardz 捕获的暗网 XSS 论坛 ShadowVault 功能售卖清单，显示 PKG/DMG 打包、自定义图标、额外付费苹果开发者签名及钥匙串/钱包窃取能力](../../../../assets/report_screenshots/p1_perm/guardz-com-913f5bb34a_91763425.png)

#### 阶段 2：规避门禁拦截与诱导运行安装

* **行为序列与强迫交互**：
  1. 受害者接触并下载经伪装图标与有效开发者签名封装的恶意 `.dmg` / `.pkg` 安装包。
  2. 借助有效代码签名，恶意载体得以绕过部分面向未签名软件的拦截检查，提升受害者主动双击并交互执行的信任度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统密码与钥匙串访问诱导

* **行为序列与强迫交互**：
  1. ShadowVault 宣传能力与同期 Atomic Stealer 等主流 macOS 窃密木马高度重合；ReliaQuest 指出该波 macOS 窃密家族普遍通过伪造系统认证对话框（AppleScript 弹窗欺骗）诱导用户输入本机 macOS 登录密码。
  2. 攻击逻辑借合法弹窗视觉假象获取并校验用户口令，从而解锁并提取本地钥匙串及受保护的凭据存储。
* **真实诱骗原话 / 界面文案**：原文未披露 ShadowVault 独立样本的逐字弹窗文案（ReliaQuest 指出 2023 年同期 macOS 窃密木马普遍采用仿冒系统偏好设置的密码输入弹窗话术诱导用户输入系统口令）。

#### 阶段 4：全量解密收割与多通道外传

* **行为序列与强迫交互**：
  1. 窃密程序在后台静默提取并解密 macOS 钥匙串数据库，同时收集超过 50 款 Chromium 内核浏览器（Chrome、Edge、Opera、Vivaldi、Brave、Yandex 等）与 Firefox 的密码、Cookie、信用卡及扩展数据。
  2. 载荷同步抓取并解密主流浏览器与桌面加密货币钱包（MetaMask、Coinomi、Binance、Coinbase、Atomic、Exodus、Keplr、Phantom、Trust、TronLink、Martian）、Telegram 会话数据及可按后缀自定义的本地文件，完成强制解密后打包为 ZIP 归档并支持同步多路回传至攻击者接收端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **签名滥用与静态免杀打包思路**：ShadowVault 通过租售经合法 Apple 开发者证书签名的 `.pkg`/`.dmg` 构建并支持自定义图标，直接削弱仅依赖签名状态或 Gatekeeper 默认放行策略的防护边界。
* **同类 macOS 窃密技术共性**：据 ReliaQuest 对 2023 年多款 macOS 信息窃取器的对比分析，该类家族普遍依赖 AppleScript 伪造系统口令弹窗、结合目录服务校验口令正确性，并调用系统钥匙串工具与浏览器数据目录读取接口集中采集明文凭据与加密资产。
* **端侧防御要点**：切勿仅因应用具备有效开发者签名即予放行；应强制限制应用来源、启用终端检测与响应（EDR）监控新落地应用触发伪造认证弹窗及集中读取钥匙串、浏览器凭据与钱包目录的异常行为，并在确认感染后及时隔离主机、吊销活跃会话与轮换全部凭据。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Guardz Uncovers A New Threat Targeting macOS – ShadowVault - Guardz](https://guardz.com/blog/guardz-uncovers-a-new-threat-targeting-macos-shadowvault)
  * [5 macOS Infostealers Making Waves Right Now - ReliaQuest](https://reliaquest.com/blog/5-macos-infostealers)
