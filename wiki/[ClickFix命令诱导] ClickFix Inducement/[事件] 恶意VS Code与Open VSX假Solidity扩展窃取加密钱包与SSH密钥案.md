# [事件] 恶意VS Code与Open VSX假Solidity扩展窃取加密钱包与SSH密钥案

* **攻击类型**：IDE 扩展市场仿冒投毒 · 高仿合法 Solidity 智能合约插件（零宽字符/形近字仿冒与刷量伪装）诱导安装后静默植入远控与窃密载荷
* **活跃时间与地区**：2025 年 9 月 – 2026 年 8 月（Checkmarx 捕获 `juanblan281.solid281` 于 2026 年 1 月 8 日 21:08 UTC 上架、1 月 9 日 15:47 UTC 下架；Aviatrix 披露 `Solidity Pro` 系列活跃于 2026 年 8 月）；波及全球 Web3 / 区块链开发者及计算机软件、IT、金融科技行业终端；量化规模：`Solidity Pro` 系列预估导致约 50 万美元经济损失及平均 7 天业务停机，历史仿冒包 `ShowSnowcrypto`（假冒 `"Solidity Language Support"`）通过刷量达到近 290 万次安装量甚至超越正版插件
* **涉事软件与样本**：仿冒 Juan Blanco 官方正版 `"Solidity"` 扩展（GitHub：`juanfranblanco` / `juanblanco`）；恶意发布者与扩展 ID 包括 `helper-beeps.solidity-pro`、`web3devtoolsx.solidity-pro`（统称 `'Solidity Pro'`，v1.0.0–2.4.x 及 v3.0.0+）、`juanblan281.solid281`（显示名含零宽字符 `solidit\u200b\u200by\u200b`）、`ShowSnowcrypto`（假冒 `"Solidity Language Support"`）、Open VSX 上的 `juan-blanco` 与 `juanbIanco`（大写 `I` 仿冒小写 `l`）；关联组织与家族包括 **WhiteCobra**、**MUT-9332**、**GlassWorm** 关联特征、**Lumma Stealer**、**ScreenConnect**（`ScreenConnect.ClientSetup.msi`，SHA-256：`27839e28629d80a917e2f0b0cbc2c1d87a3b2ab7b620d133672712b801104236`）；分发与 C2 渠道包括 Open VSX、VS Code Marketplace、GitHub、Cloudflare Workers、Telegram Bot、`meow[.]undefined21[.]com:8040`（`http[:]//meow[.]undefined21[.]com:8040/Bin/ScreenConnect.ClientSetup.msi?e=Access&y=Guest`）及 `c[.]undefined21[.]com:4444`；本地落地与持久化路径包括 `%TEMP%\extension.bat`、`/tmp/.test.py`、`~/Library/LaunchAgents/com.example.testscript.plist` 及 `~/.config/systemd/user/testscript.service`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：扩展市场高仿上架与视觉/数据欺骗

* **行为序列与强迫交互**：
  1. 攻击者在 VS Code Marketplace 与 Open VSX 登记处批量注册与合法开发者 `juanfranblanco` / `juanblanco` 高度相似的账号（如 `juanblan281`、`juan-blanco`、`juanbIanco`、`helper-beeps`、`web3devtoolsx`、`ShowSnowcrypto`）。
  2. 恶意插件完全复制正版 Solidity 扩展的描述文本与页面排版，并采用技术手段隐藏伪装痕迹：例如 `juanblan281.solid281` 在显示名称中插入 Unicode 零宽字符（`solidit\u200b\u200by\u200b`），在人类开发者界面中渲染效果与正版 `"solidity"` 完全一致；部分团伙（如 `ShowSnowcrypto`）更通过人工刷量将安装次数抬升至近 290 万次，超越正版插件以骗取信任。
  3. 开发者在 IDE 扩展面板或 Open VSX 搜索 `"Solidity"` 准备开展智能合约开发时，误将高仿扩展当作官方工具点击安装。
* **真实诱骗原话 / 界面文案**：

> **【扩展市场仿冒插件展示名称】**
> * `"Solidity Pro"`（Solidity 专业版——Open VSX 及 GitHub 恶意扩展名称）
> * `"Solidity Language Support"`（Solidity 语言支持——`ShowSnowcrypto` 刷量仿冒扩展名称）
> * `"solidit\u200b\u200by\u200b"`（利用零宽字符在界面伪装成 `"solidity"` 的显示名称）

#### 阶段 2：IDE 启动自动激活与延时规避

* **行为序列与强迫交互**：
  1. 在 `juanblan281.solid281` 中，扩展清单将激活事件配置为 `onStartupFinished`，开发者安装插件或下次启动 VS Code 打开项目时无需任何额外操作，即刻触发 `webpack.js` 中的重度混淆加载器。
  2. 在 `Solidity Pro`（`helper-beeps.solidity-pro`、`web3devtoolsx.solidity-pro`）系列中，早期版本（v1.0.0–2.4.x）在后台向 Cloudflare Workers 拉取加密 Python 载荷，而 v3.0.0 及以上版本进一步内建完整窃密模块并采用延时激活策略——在安装数小时甚至数天后才执行恶意逻辑，以规避安装瞬间的沙箱与行为关联告警。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面弹窗话术（该阶段通过 IDE 自动激活静默执行）。

#### 阶段 3：跨平台权限绕过、远控植入与持久化

* **行为序列与强迫交互**：
  1. **Windows 链路（`juanblan281.solid281`）**：扩展向 `%TEMP%\extension.bat` 释放批处理脚本，先检查 `Program Files (x86)` 下是否已存在 `"ScreenConnect Client"` 目录（防止重复安装），随后通过 PowerShell `Start-Process ... -Verb RunAs` 触发 UAC 提权，调用 `Add-MpPreference` 将 `Program Files (x86)` 整目录加入 Microsoft Defender 实时与计划扫描排除列表，并利用 `msiexec /qn /norestart` 从 `meow[.]undefined21[.]com:8040` 静默安装 ScreenConnect 客户端（RAT），完成后自删除批处理脚本。
  2. **macOS / Linux 链路（`juanblan281.solid281`）**：在 `/tmp/.test.py` 释放经 XOR 加密通信的 Python 交互式反向 Shell 植入体，连向 `c[.]undefined21[.]com:4444` 上报 `__NAME__:user@host` 标识并在 PTY 下派生 `/bin/bash`；macOS 侧写入带 `RunAtLoad` 属性的 `~/Library/LaunchAgents/com.example.testscript.plist` 并通过 `launchctl load` 持久化；Linux 侧尝试创建 `~/.config/systemd/user/testscript.service` 并启用用户级 systemd 服务（因模板中 `scriptPath` 变量未定义而在部分环境持久化失败）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：加密钱包、开发凭据与密钥收割外传

* **行为序列与强迫交互**：
  1. 恶意扩展及 ScreenConnect RAT 在获得开发机控制权后，横向扫描并收集浏览器配置档案（Browser Profiles）、加密货币钱包及助记词（如 MetaMask、Coinbase 等钱包库）、源码托管平台令牌、各类 API 密钥（含 AWS 访问密钥与会话令牌）、SSH 私钥以及 Telegram Bot 令牌。
  2. 在 `Solidity Pro` 案件中，窃取的数据打包后通过 Telegram Bot 通道直接回传至攻击者控制的远端频道，造成智能合约开发密钥与链上数字资产失窃（预估损失约 50 万美元）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **名称混淆与反审查标记**：
  * **Unicode 零宽字符伪装**：在扩展显示名 `solidit\u200b\u200by\u200b` 中嵌入不可见字符 `\u200b` 绕过基于精确字符串匹配的扩展黑名单审查，同时在视觉上保持与正版完全一致。
  * **恶意源码“名片”挑衅**：Checkmarx 在 `webpack.js` 混淆加载器顶部发现由 Unicode 字符组成的 ASCII Art 与面向安全分析人员的嘲讽注释，其中包含指向此前 GlassWorm 扩展蠕虫事件的特定表情组合 `"🥛🪱"`。
* **多阶段载荷与防御绕过特征**：
  * **Windows Defender 排除与静默安装**：批处理脚本显式禁用 `Program Files (x86)` 目录的 Defender 实时/计划扫描并配合 `msiexec /qn` 实现无界面后台部署。
  * **协议与通道隐藏**：`Solidity Pro` 早期借助合法的 Cloudflare Workers 托管加密 Python 载荷，后期切换至 Telegram Bot API 实现隐蔽外传；`juanblan281` 则利用 XOR 编码封装反向 Shell 流量并支持 `__PING__`/`__PONG__` 心跳保活。
* **高阶行为面**：该攻击链涵盖 IDE 扩展持久化、浏览器与本地密钥凭据窃取以及云服务/即时通讯接口数据外传等核心战术阶段。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malicious 'Solidity Pro' VS Code Extensions Steal Developer Credentials - Aviatrix (2026)](https://aviatrix.ai/threat-research-center/solidity-pro-vs-code-extensions-steal-crypto-wallets-api-keys-and-credentials-2026)
  * [Solidity devs targeted again: Malicious VS Code extension drops ScreenConnect RAT - Checkmarx](https://checkmarx.com/zero-post/solidity-devs-targeted-again-malicious-vs-code-extension-drops-screenconnect-based-remote-access-trojan-rat)
