# [事件] Google Ads仿冒Homebrew官网夹带Base64命令投递macOS窃密木马案

* **攻击类型**：恶意搜索引擎广告（Malvertising）+ ClickFix 命令诱导 / 混杂合法命令的剪贴板载荷投递（被盗广告主账号投放 + 流量斗篷 + Base64/AES 加密加载器 + JXA 与伪装 DMG 载荷）
* **活跃时间与地区**：2025 年 1 月至 2026 年 11 月（历史 Homebrew 仿冒浪潮始于 2025 年 1 月并持续至 2026 年 5 月；Cato Networks 追踪的本轮 Claude Code、Codex 与 Homebrew 关联基础设施分析覆盖 2026 年 8 月至 11 月，报告于 2026 年 11 月 19 日发布） · 面向全球 macOS 开发人员与技术从业者（引用历史研究统计追踪至少 85 个关联钓鱼域名，本次报告未披露具体感染人数与损失金额）
* **涉事软件与样本**：
  * **仿冒工具与诱饵域名**：仿冒 Homebrew（`nomeibrew[.]com`、`homebrexwin[.]com`、`storageprofiler[.]com`，以及历史同类域 `brewe[.]sh`、`hombrewe[.]sh`）、仿冒 Claude Code（`parentpreneurx[.]com`、`claud-tips[.]com`、`cli-desktop[.]com`、`claude-tools[.]com`）与仿冒 Codex（`codex-notes[.]com`、`cli-codex[.]com`、`codex-craft[.]com`、`codex-desk[.]com`、`swiftsaverfin[.]com` 配 `TALLY` 良性诱饵页）
  * **载荷投递与关联 C2 域/仓库**：`pirloz[.]com`（`/FRpC3gIThWre.js`）、`vine-96[.]com`（`/curl/iojaglaf/t1f6kticgr6nt9nplkh[.]dat` 与 `/N_8qoQC3gmx9CFmwN9nMJ4QoUZtKZ1ua1ThNulPR4kU/Vert/update`）、`grove-satin[.]com`（`/api/metrics/run?event=pasted`）、`basequill9[.]com`、`stride25[.]com`、`plume-compass[.]com`、`sic180[.]com`、`mossmesh17[.]com`、`aspencore18[.]com`、`atlas-compass[.]com`、`quill-flint[.]com`、`kmtxyn[.]com`（`/agent`）、GitHub 仓库 `daynotest/daynoteupdta`（`cdn.jsdelivr[.]net/gh/daynotest/daynoteupdta@main/autoupd.note`）与 `daynotest/daynoteupdt`
  * **涉事样本与端侧产物**：关联 Atomic macOS Stealer（AMOS，历史同行研究亦关联 Odyssey 与 MacSync）；Claude 链原生载荷（`/tmp/helper`、`sample.bin`）；JXA 链伪造 Finder 应用（`~/Library/Application Support/com.apple.finder.cloud/Finder.app/Contents/MacOS/C8CB130D`，Bundle ID `com.apple.finder.cloud`，标记文件 `.brewhome`）；Homebrew 关联恶意 arm64 应用样本 `DayNote`（临时脚本 `${TMPDIR:-/tmp}/daynote-helper-run.sh`、缓存脚本 `~/Library/Caches/DayNote/updates/remote.sh` 与 `commands.sh`、日志 `~/Library/Logs/DayNote-helper.log`、UA `DayNote-helper`）
  * **样本 SHA-256 哈希**：
    * Claude 载荷 `sample.bin`：`fcb74c3c5134a97b5bc90b2e0bad67a8e3044f769f844313e21069c7480d97cd`
    * Claude ARM64 样本：`48db5d715c583b4495ee1e3095f097ed9bc04625e4516e1fa437fcb374fec249`
    * Claude x86_64 样本：`1f252b86edddda142a69cf9059b67a4aa842f7fd8aedbfdd6937850138e3a63e`
    * JXA 加载器：`780877f5f10a45a21c919ff3ebf8624ac69561afb287acdce3013648983b5bb7`
    * JXA 链父样本 `C8CB130D`：`36d7659398de3c7e22652835316db5b20549e010c1460038c3bf368a7d00767c`
    * JXA 链 ARM64 切片/产物：`d3dfa772a1f13445016981cdd8b340ede45f35edc3964079dc025974f745befb`
    * JXA 链 x86-64 切片/产物：`8b102288e2f98666dd2ccfdc26fb37ab17454488e997f496923c3f65983b499`
    * `DayNote` 样本投递的最终载荷：`9732efd486aee9ccf668f263fcdacda9c3e2d78d8d5e82bf8ee11c98500f4431`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：滥用被盗企业广告账户置顶假站与流量斗篷分流

* **行为序列与强迫交互**：
  1. 攻击者疑似盗用或滥用真实合法企业（其原有业务与开发工具毫无关联）的 Google Ads 广告主账户与身份，针对开发者常见搜索词（如 `"claude code mac download"`、Codex、Homebrew 等）投放赞助置顶广告。在其中一个被捕获的案例中，一家健康与营养品企业的广告主资料里并存着其正常产品推广与一条恶意 Codex 广告，该 Codex 广告甚至还残留着健康产品的文字片段。
  2. 开发者点击赞助搜索结果后，经 Google `/url` 重定向链路（部分请求带有 `source=gmail` 与广告追踪参数）跳转至仿冒安装落地页（如 `parentpreneurx[.]com`、`homebrexwin[.]com`、`storageprofiler[.]com`）。
  3. 落地页部署了流量斗篷（Traffic Cloaking）逻辑：在特定访问条件下展示单条命令安装诱饵页，而在其他访问条件下（如安全扫描或非目标特征访客）则返回良性内容（如 `swiftsaverfin[.]com` 上记录到的假 `TALLY` 良性诱饵页），以干扰安全审查与溯源分析。
* **真实诱骗原话 / 界面文案**：

> **【搜索触发词与重定向参数】**
> * 搜索词：`"claude code mac download"`（Claude Code Mac 下载）
> * 重定向来源标记：`source=gmail`
>
> **【原文转述话术】**
> * 疑似被劫持投放的恶意 Codex 广告在展示开发者工具推广内容的同时，仍夹杂原健康与营养品广告主的健康产品宣传语片段。

#### 阶段 2：高仿安装页面与混杂合法指令的「一键复制」命令注入

* **行为序列与强迫交互**：
  1. **Homebrew 仿冒站混合命令链（`nomeibrew[.]com`）**：用户访问仿冒 Homebrew 站点后，页面请求 `/api/track.php?get_settings=1` 获取安装配置；服务端接口返回一条真实的 `brew.sh` 重定向链接，以及一段定制终端命令——攻击者将经过 Base64 编码的 `pirloz[.]com`（`/FRpC3gIThWre.js`）下载指令（使用 `curl -k` 禁用 TLS 证书校验）前置拼接在真实的 Homebrew 官方安装命令之前，只有当恶意下载执行成功时才会继续运行正牌 Homebrew 安装流程，借熟悉的合法安装字符序列掩人耳目。
  2. **Claude / Codex ClickFix 命令链（`parentpreneurx[.]com`）**：仿冒安装页面将工具部署包装成开发者熟悉的“单条终端命令安装”，引导用户在 macOS Terminal 中粘贴执行。该命令先回显一条 Apple App Store 官方 URL 以制造可信错觉，随后解码隐藏在 Base64 字符串中的恶意加载器 URL，从 `vine-96[.]com` 拉取脚本并直接通过管道送入 `zsh` 执行。
  3. **独立 DMG / JXA 变体分支**：除直接复制终端命令外，同一追踪周期还观测到 `claude-tools[.]com` 提供 DMG 下载与 JXA ClickFix 链，以及与 `nomeibrew[.]com`、`pirloz[.]com` 关联的独立 `DayNote` arm64 macOS 磁盘映像（`.dmg`）应用分发链。
* **真实诱骗原话 / 界面文案**：

> **【遥测事件与页面伪装标记】**
> * 粘贴遥测接口：`/api/metrics/run?event=pasted`
> * Homebrew 仿冒配置接口：`/api/track.php?get_settings=1`
>
> **【原文转述话术】**
> * Claude 仿冒落地页（`parentpreneurx[.]com`）将安装伪装为一条便捷终端命令，且命令首先在终端回显一条 Apple App Store 网址，再暗中解码执行 `vine-96[.]com` 脚本。
> * Homebrew 仿冒站点（`nomeibrew[.]com`）通过设置接口在真实 `brew.sh` 安装指令之前前置嵌入 Base64 编码的 `pirloz[.]com` 下载请求（搭配 `curl -k`）。

#### 阶段 3：端内多层解密加载、虚假报错遮掩与更新通道劫持

* **行为序列与强迫交互**：
  1. **Shell 加载器解密与遥测上报（Claude / Codex 链）**：受害者在 Terminal 粘贴回车后，脚本将恶意逻辑伪装成“更新与缓存维护”工作，通过变量拼接重构敏感命令名，并经计算派生密钥解密 AES-128-CTR 容器后用 `gunzip` 解压执行。解码阶段在后台向 `grove-satin[.]com/api/metrics/run?event=pasted` 发送携带用户与 `BuildID` 请求头的 HTTP POST 遥测，同时异步从 `vine-96[.]com` 拉取下一阶段二进制写入 `/tmp/helper`，清除扩展属性并赋予可执行权限后启动（该行为链与 SANS 披露的 AMOS 感染链高度吻合）。
  2. **JXA 主机画像派生密钥与虚假安装失败提示（`claude-tools[.]com` 链）**：通过 ClickFix 触发的 JXA 脚本先对受害主机环境进行画像采样，利用主机特征派生出解密密钥以解锁内嵌下载器；随后从 `kmtxyn[.]com/agent` 拉取 macOS 可执行文件，在用户可写的 `~/Library/Application Support/com.apple.finder.cloud/` 下构造伪造的 `Finder.app/Contents/MacOS/C8CB130D` 并启动，同时在界面弹出一条**虚假的安装错误提示（false installation error）**掩盖后台已启动的恶意程序。
  3. **`DayNote` 应用远端更新脚本拉取（`nomeibrew[.]com` / `pirloz[.]com` 关联链）**：受害者打开伪装 DMG 中的 arm64 应用 `DayNote` 后，内置辅助脚本以 `DayNote-helper` UA 通过 jsDelivr CDN 从 GitHub 账号 `daynotest` 的 `daynoteupdta` 仓库 `@main` 分支拉取 `autoupd.note` 更新指令（因指向可变主分支，攻击者在分发后再行替换远端内容）。该更新文本内嵌 Base64 编码 URL，后续 shell 阶段同样使用 AES-128-CTR 解密与 gzip 解压，下载最终 macOS 载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `claude-tools[.]com` JXA 链在后台构建并启动伪造 `Finder.app` 时，向受害者前台展示虚假的安装报错信息（false installation error）以转移怀疑。
> * Claude 壳加载器在脚本内部将恶意执行步骤伪装为常规的更新与缓存维护任务。

#### 阶段 4：端侧窃密落地（AMOS 等窃密木马）

* **行为序列与强迫交互**：
  1. 最终原生载荷（如关联的 Atomic macOS Stealer / AMOS 及同源变体）在无额外明显交互的情况下静默驻留并运行，利用 macOS 终端/应用上下文收割开发者浏览器凭据、会话 Cookie、钥匙串及钱包/SSH 等高价值资产。
  2. 除 `C8CB130D` 与 `DayNote` 链最终载荷的家族归属尚未在当前报告中最终定性外，Claude 与 Codex 共享基础设施链的载荷与遥测特征明确支持与 AMOS 投递体系相关联；既往同主题追踪亦记录到仿冒 Homebrew 页面通过 `brewe[.]sh`、`hombrewe[.]sh` 等 85 余个域名分发 AMOS、Odyssey 与 MacSync Stealer。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Shell 加载器混淆与端侧落地路径**：
  * Claude/Codex 链与 `DayNote` 链均采用“变量拼接重构命令名 + 计算派生 AES 密钥 + AES-128-CTR 解密 + `gunzip` 解压 + `eval`”的加密壳设计；落地二进制先写入 `/tmp/helper`，清除 macOS 隔离/扩展属性（extended attributes）并 `chmod +x` 后启动。
* **JXA 环境绑定密钥派生与伪装 Bundle 结构**：
  * `claude-tools[.]com` 下发的 JXA 加载器（SHA-256：`780877f5f10a45a21c919ff3ebf8624ac69561afb287acdce3013648983b5bb7`）利用宿主机环境特征计算解密密钥解锁内嵌下载器，从而阻止脱离目标宿主的离线静态解密或沙箱直接复现。
  * 落地持久化路径伪装为系统 Finder 组件：`~/Library/Application Support/com.apple.finder.cloud/Finder.app/Contents/MacOS/C8CB130D`（Bundle ID：`com.apple.finder.cloud`），并在磁盘留下标记文件 `.brewhome`。
* **可控后置投毒与关键样本路径**：
  * `DayNote` 通过 `hxxps://cdn.jsdelivr[.]net/gh/daynotest/daynoteupdta@main/autoupd.note` 动态读取 `@main` 分支更新脚本，落地至 `${TMPDIR:-/tmp}/daynote-helper-run.sh`、`~/Library/Caches/DayNote/updates/remote.sh` 与 `commands.sh`，并记录运行日志至 `~/Library/Logs/DayNote-helper.log`。
  * `nomeibrew[.]com` 通过 `/api/track.php?get_settings=1` 返回含 `curl -k` 的混合安装指令，将未经证书校验下载的 `hxxps://pirloz[.]com/FRpC3gIThWre.js` 置于正版 `brew.sh` 安装指令之前。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Threat Actors Abuse Suspected Compromised Google Ads Accounts to Target Developers - Cato Networks](https://www.catonetworks.com/blog/threat-actors-abuse-suspected-compromised-google-ads-accounts-to-target-developers-with-fake-tools)
