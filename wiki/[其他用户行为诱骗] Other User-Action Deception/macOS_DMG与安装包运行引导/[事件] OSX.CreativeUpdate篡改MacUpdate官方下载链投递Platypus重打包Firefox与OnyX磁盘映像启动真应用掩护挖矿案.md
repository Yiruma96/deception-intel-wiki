# [事件] OSX.CreativeUpdate篡改MacUpdate官方下载链投递Platypus重打包Firefox与OnyX磁盘映像启动真应用掩护挖矿案

* **攻击类型**：供应链下载链篡改与套壳应用诱导（Platypus 重打包掩护 + 持久化门罗币挖矿）
* **活跃时间与地区**：2018 年 2 月 1 日—2 日（仿冒域名注册于 2018 年 1 月 23 日） · 全球（通过软件聚合门户 MacUpdate.com 分发） · 披露受影响软件包括 Firefox 58.0.2、OnyX 与 Deeper 三款热门应用，矿池归属账号为 `walker18@protonmail.ch`
* **涉事软件与样本**：
  * 伪装应用与打包器：伪装 Firefox（58.0.2）、OnyX、Deeper，采用开源脚本封装工具 Platypus 构建恶意应用外壳（主二进制如 `Deeper.app/Contents/MacOS/Deeperd`，进程名涉及 `MozillaFirefox` 等）
  * 签名信息：DMG 磁盘映像携带有效 Apple 开发者签名（Developer ID：`Ramos Jaxson`）
  * 恶意家族：`OSX.CreativeUpdate`（Malwarebytes 检出名 `OSX.CreativeUpdater`）
  * 钓鱼/分发域名与托管：MacUpdate.com（官方下载按钮链接遭篡改）、`titaniumsoftware.org`（仿冒 Titanium Software 正版域名 `titanium-software.fr`）、`download-installer.cdn-mozilla.net`（仿冒 Mozilla 官方 `mozilla.net`）、`public.adobecc.com`（托管二阶段载荷 `mdworker.zip` 及配置 `MacOS.plist`）
  * 矿池与持久化组件：MinerGate 门罗币矿池（`minergate.com`，命令行挖矿器 `minergate-cli` 伪装为 `mdworker` / `sysmdworker`，参数 `-user walker18@protonmail.ch -xmr`）；持久化文件 `~/Library/LaunchAgents/MacOSupdate.plist`、`~/Library/LaunchAgents/MacOS.plist`、`~/Library/mdworker/`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：供应链下载链篡改与仿冒域名引流

* **行为序列与强迫交互**：
  1. 2018 年 2 月 1 日前后，攻击者入侵第三方 macOS 软件聚合下载门户 MacUpdate.com，篡改网站上 Firefox 58.0.2、OnyX 与 Deeper 三款高人气应用的官方下载链接。
  2. 原属 Titanium Software（`titanium-software.fr`）的 OnyX 与 Deeper 下载地址被替换为攻击者于 1 月 23 日提前注册的仿冒域名 `titaniumsoftware.org`；Firefox 下载地址被指向仿冒 Mozilla CDN 的 `download-installer.cdn-mozilla.net`，借视觉高度相似的域名欺骗信任。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体页面弹窗或额外诱骗话术，攻击完全依托篡改后的正规聚合站下载入口与高仿官方域名完成引流。

![阶段 1 实景（报告原图）：MacUpdate 官方编辑 Jess-MacUpdate 于 2018 年 2 月 2 日在受影响页面评论区发布的致歉与自查公告，确认自 2 月 1 日起 Firefox 58.0.2、OnyX 与 Deeper 下载链遭篡改并列出恶意驻留路径](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-bb8cdac595_ebd0fb89.png)

#### 阶段 2：高仿磁盘映像挂载与拖拽安装诱导

* **行为序列与强迫交互**：
  1. 受害者从被篡改的下载链获取恶意 `.dmg` 磁盘映像。映像外观与常规正版 macOS 应用安装包高度一致，界面提示用户按习惯将应用图标拖入 `Applications`（应用程序）目录。
  2. 由于外层 `.dmg` 使用名为 `Ramos Jaxson` 的有效 Apple 开发者签名签发，用户双击运行被拖入的应用时可绕过未签名侧载拦截，直接通过 Gatekeeper 校验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 `.dmg` 挂载窗口的逐字文案，仅指出其沿用正版应用常规拖拽至 `Applications` 目录的界面引导方式。

![阶段 2 实景（报告原图）：恶意 Deeper.app 内部包目录结构，可见 Contents/MacOS/Deeperd 主加载器与 Contents/Resources 下并存的 script 脚本及内嵌诱饵应用 OnyX](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-bb8cdac595_8755fe08.png)

#### 阶段 3：真应用掩护启动与版本错位暴露

* **行为序列与强迫交互**：
  1. 用户双击启动套壳应用后，Platypus 生成的外壳程序执行 `Contents/Resources/script`，首先尝试调用 `open` 启动内嵌在 `Resources` 目录中的真实诱饵应用（如正版 `Firefox.app`），试图在用户面前呈现正常软件界面以消除怀疑。
  2. 由于打包质量粗糙，部分样本的掩护逻辑出现明显异常：恶意 OnyX 外壳支持 OS X 10.7 及以上系统，但内嵌的正版诱饵 OnyX 要求 macOS 10.13，导致 10.7–10.12 用户仅后台运行恶意外壳而前端毫无窗口弹出；在 Deeper 样本中，攻击者更是误将 `OnyX` 而非 `Deeper.app` 放入 `Resources` 目录，致使 `open Deeper.app` 直接失败。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方文字话术。

#### 阶段 4：静默持久化与门罗币算力劫持

* **行为序列与强迫交互**：
  1. 启动诱饵应用的同时，脚本在后台检查 `~/Library/mdworker/mdworker` 是否已存在：若已感染则直接结束外层 dropper 进程（如 `killall MozillaFirefox` 或 `killall Deeperd`）；若未安装则从合法云存储 `public.adobecc.com` 拉取 `mdworker.zip` 并解压至默认隐藏的 `~/Library/` 目录。
  2. 载荷将 `MacOSupdate.plist` 移入 `~/Library/LaunchAgents/`，等待 300 秒后通过 `launchctl` 加载常驻。该代理随后从 `public.adobecc.com` 拉取更新二阶段 `~/Library/LaunchAgents/MacOS.plist` 并启动挖矿组件。
  3. 最终执行的 `~/Library/mdworker/mdworker`（或 `sysmdworker`）实为 `minergate-cli` 命令行挖矿程序，持续以 `-xmr` 参数占用系统 CPU 挖掘门罗币（Monero），并定期连接 `minergate.com` 以 `walker18@protonmail.ch` 账号结算算力收益。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方文字话术。

---

### 真实样本静态逆向与代码对抗特征

* **Platypus 封装 Bundle 结构**：外层由 Platypus 将壳脚本编译包装为标准 `.app` 目录（包含 `_CodeSignature`、`Info.plist`、`MacOS/Deeperd` 等可执行体，以及 `Resources/AppSettings.plist`、`Resources/MainMenu.nib`、`Resources/script` 和内嵌正版诱饵程序）。
* **两级 LaunchAgent 持久化链与配置键特征**：
  * 一级代理 `~/Library/LaunchAgents/MacOSupdate.plist`（`Label`: `MacOSupdate`，`RunAtLoad`: `true`）负责在加载时重置并从 `public.adobecc.com` 更新二级代理配置，实现载荷动态热更新。
  * 二级代理 `~/Library/LaunchAgents/MacOS.plist` 通过 `ProgramArguments` 调用 `sh -c`，以内置矿池凭证 `-user walker18@protonmail.ch -xmr` 启动伪装为系统索引进程名的挖矿程序 `~/Library/mdworker/mdworker`（或 `sysmdworker`）。
* **合法云托管与系统进程名混杂**：利用 `public.adobecc.com` 托管恶意载荷与配置文件以规避基于黑名单域名的网络拦截；将恶意目录与二进制命名为 `mdworker` / `sysmdworker`、`MacOS.plist` / `MacOSupdate.plist`，借 macOS 原生 Spotlight 索引进程及系统命名习惯降低用户排查敏感度。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Mac Cryptominer OSX.CreativeUpdate Distributed via a MacUpdate Hack - Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2018/02/new-mac-cryptominer-distributed-via-a-macupdate-hack)
  * [The Mac Malware of 2018: OSX.CreativeUpdate Trojanized Bundle Analysis - Objective-See](https://objective-see.org/blog/blog_0x3C.html)
