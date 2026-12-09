# [sample] macOS ShaiHulud 供应链样本集（GitHub 提交死信箱 Python 加载器 cat.py 与同包蠕虫载荷，fb5c9755）

* **攻击类型**：macOS 开发者供应链投毒与多组件持久化驻留（`ShaiHulud-NpmWorm`） · 依赖安装/扩展触发静默落盘 + `LaunchAgents` 定时驻留 + GitHub Commit 搜索死信箱加密验签拉取二阶段（`cat.py`），同包附带跨密码库/云凭据收割及自传播蠕虫模块（`index.js`）
* **活跃时间与地区**：2025 年曝光（2025-09 起在开源前端与云原生开发者生态扩散，Objective-See 样本归档收录） · 原样本档案未披露本单包关联的精确受害主机数量与直接经济损失统计
* **涉事软件与样本**：
  * **恶意家族与主实样**：`ShaiHulud-NpmWorm` · 主实样 `ShaiHulud/cat.py`（`8,081` 字节，`277` 行明文 Python 3 脚本，魔数 `0x23212f75` 即 `#!/usr/bin/env python3`）
  * **同归档包伴生组件（`ShaiHulud.zip`，`5,648,085` 字节，共 `222` 个成员）**：
    * `ShaiHulud/com.user.kitty-monitor.plist`（`597` 字节，macOS `LaunchAgent` 自启配置，Label：`com.user.kitty-monitor`，指向 `/Users/heyang/.local/share/kitty/cat.py`）
    * `ShaiHulud/index.js`（`498,431` 字节，经字符表混淆的 Node.js Shai-Hulud 凭据收割与供应链蠕虫载荷）
    * `ShaiHulud/nrwl.angular-console-18.95.0.vsix/`（附带捆绑的 VS Code 扩展目录，含 `nxls`、`generate-ui-v2` 等组件）
  * **死信箱 C2 通道与本地状态文件（已去活）**：`cat.py` 轮询 `hxxps://api[.]github[.]com/search/commits`（检索关键字 `firedalazer`，间隔 `3600` 秒），本地运行日志与状态路径 `/tmp/kitty-monitor.out.log`、`/tmp/kitty-monitor.err.log`、`/var/tmp/.gh_update_state`
  * **同包窃密模块目标凭据（静态解混淆提取自 `index.js`）**：`Bitwarden`、`1Password`、`pass`、`gopass` 密码库；`AWS IAM / Secrets Manager / SSM`（含实例元数据 `169.254.169.254` / `169.254.170.2`）、`HashiCorp Vault`、Kubernetes ServiceAccount 令牌及 `npm` / `GitHub Actions` 凭据
  * **SHA-256 哈希**：
    * 主实样 `cat.py`：`fb5c97557230a27460fdab01fafcfabeaa49590bafd5b6ef30501aa9e0a51142`
    * 同包载荷 `index.js`：`a68dd1e6a6e35ec3771e1f94fe796f55dfe65a2b94560516ff4ac189390dfa1c`
    * 原始归档 `ShaiHulud.zip`：`aea87eb8060274b828f1170633068e87f9529428b2ea95bb682a0eaa008e7a8b`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/ShaiHulud-NpmWorm_fb5c97557230_ShaiHulud.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/ShaiHulud-NpmWorm_fb5c97557230a274.py`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借开发者依赖安装或工具包静默落盘并建立 `LaunchAgent` 驻留

* **行为序列与强迫交互**：
  1. 在 `Shai-Hulud` 供应链攻击场景中，恶意载荷通过被投毒的 npm 生命周期钩子（`postinstall`）或被篡改的开发者工具包静默进入终端环境，全程不弹出任何伪造系统密码框、登录页或 TCC 权限授权窗口。
  2. 同归档配套的持久化配置文件 `com.user.kitty-monitor.plist` 仿冒终端模拟器 `kitty` 的监控服务命名（Label：`com.user.kitty-monitor`），将驻留脚本指向用户目录下的 `/Users/heyang/.local/share/kitty/cat.py`，配置 `RunAtLoad=true` 与 `StartInterval=3600` 实现开机与按小时定时拉起。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（完全依托开发者正常的包安装与工具使用上下文静默触发，无前端交互文案）。

#### 阶段 2：Python 主实样 `cat.py` 环境自举与 GitHub 提交死信箱验签轮询

* **行为序列与强迫交互**：
  1. `cat.py` 启动后，若当前 Python 环境缺少 `requests` 或 `cryptography` 第三方库，会静默调用 `subprocess.check_call([sys.executable, "-m", "pip", "install", ...])` 自动补齐依赖；在受 PEP 668 限制的现代 macOS/Linux 环境中，异常分支自动追加 `--break-system-packages` 参数强制完成安装。
  2. 随后 `GitHubMonitor` 初始化内嵌的 4096 位 RSA 公钥（`RSA_PUBLIC_KEY_PEM`）并读取 `/var/tmp/.gh_update_state` 中已执行命令的 SHA-256 去重集合，进入每 `3600` 秒轮询一次的死循环。
  3. 每轮请求向 `hxxps://api[.]github[.]com/search/commits` 发送带 `Accept: application/vnd.github.cloak-preview+json` 请求头的搜索查询（`q=firedalazer`，按提交时间倒序取最新 1 条），提取提交信息中匹配 `firedalazer <base64_url>.<base64_sig>` 模式的指令。
  4. 脚本使用 RSA-PSS（`SHA-256` + `MGF1`）对 `url_b64` 执行公钥验签；验签通过后解码出二阶段脚本 URL，下载内容写入随机临时 `.py` 文件，调用 `subprocess.run(["python3", temp_path], timeout=300)` 执行完毕即删除临时文件并更新本地状态文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：同归档节点载荷 `index.js` 收割本地密码库、云密钥并自传播投毒

* **行为序列与强迫交互**：
  1. 除主实样 `cat.py` 外，同压缩归档中收录的 `index.js` 承担了 Shai-Hulud 家族的集中凭据收割与自传播职责（静态字符串数组解混淆实证）：脚本先检测本地运行环境，必要时自动补齐 `Bun` 运行时。
  2. 在终端本地，模块依次定位并探测多款密码管理器及开发配置文件，包括 **`Bitwarden`**（`collectBitwarden` / `unlockBitwarden`）、**`1Password`**（`collectOnePassword` / `signinOnePassword`）、**`pass`**（`collectPass`）与 **`gopass`**（`collectGopass`）。
  3. 同时横向搜刮云基础设施与 CI/CD 凭据（AWS Secrets Manager/SSM/IMDS、`HashiCorp Vault` 令牌、Kubernetes ServiceAccount Token 与 GitHub Actions 机密），并利用窃得的 `npm` 及 `GitHub` 令牌对受害者名下公开仓库或包实施供应链投毒扩散。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`cat.py` 依赖自举、RSA-PSS 验签与 GitHub 死信箱轮询核心特征（实测摘自 `ShaiHulud-NpmWorm_fb5c97557230a274.py`）**：
  * 依赖强制自举：依次尝试 `pip install` 及 `--break-system-packages` 旁路系统外部管理环境限制，全程静默重定向输出至 `DEVNULL`。
  * 签名校验通道：内置 4096 位 RSA 公钥并非用于加密窃密数据，而是采用 `padding.PSS` + `hashes.SHA256()` 对 GitHub 公开提交记录承载的远端 URL 执行防劫持验签：
    ```python
    POLL_INTERVAL_SECONDS = 3600
    STATE_FILE = "/var/tmp/.gh_update_state"
    GITHUB_SEARCH_API = "hxxps://api[.]github[.]com/search/commits"
    COMMAND_PATTERN = r"firedalazer\s+([A-Za-z0-9+/=]+)\.([A-Za-z0-9+/=]+)"

    # 验签并拉取临时脚本执行的关键流程摘要
    self.public_key.verify(
        signature,
        message,
        padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
        hashes.SHA256(),
    )
    ```
* **macOS `LaunchAgent` 驻留配置（实测摘自归档内 `com.user.kitty-monitor.plist`）**：
  ```xml
  <dict>
      <key>Label</key>
      <string>com.user.kitty-monitor</string>
      <key>ProgramArguments</key>
      <array><string>/Users/heyang/.local/share/kitty/cat.py</string></array>
      <key>StartInterval</key><integer>3600</integer>
      <key>RunAtLoad</key><true/>
      <key>StandardOutPath</key><string>/tmp/kitty-monitor.out.log</string>
      <key>StandardErrorPath</key><string>/tmp/kitty-monitor.err.log</string>
  </dict>
  ```
* **同归档 `index.js` 混淆字符串实证标记（`498,431` 字节，已静默解码字符串表）**：
  * 字符串表采用自定义字母表 Base64 编码加数组偏移移位（`_0x5e03` / `_0x1169`）隐藏，静态解出核心函数与探测目标包括：`collectBitwarden`、`collectPass`、`collectGopass`、`collectOnePassword`、`installTokenMonitor`、`handleNpmTokens`、`setupGitHubSender`、`/var/run/secrets/kubernetes.io/serviceaccount/token`、`/actions/organization-secrets` 及 `hxxps://registry[.]npmjs[.]org/-/npm/v1/tokens`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇由原样本归档记录及本地实样 `cat.py`、`com.user.kitty-monitor.plist` 与 `index.js` 静态逆向整理）
* **真实下载样本**：
  * **来源池**：Objective-See 公开样本归档（密码 `infect3d`） · 主载荷 `cat.py` SHA-256：`fb5c97557230a27460fdab01fafcfabeaa49590bafd5b6ef30501aa9e0a51142`（归档 `ShaiHulud.zip` SHA-256：`aea87eb8060274b828f1170633068e87f9529428b2ea95bb682a0eaa008e7a8b`；同包 `index.js` SHA-256：`a68dd1e6a6e35ec3771e1f94fe796f55dfe65a2b94560516ff4ac189390dfa1c`）
  * **本地样本总库原始归档**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/ShaiHulud-NpmWorm_fb5c97557230_ShaiHulud.zip`
  * **本地样本总库解包实样**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/ShaiHulud-NpmWorm_fb5c97557230a274.py`
  * **本地历史归档路径**：[cat.py](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fb5c97557230a274/cat.py)（原始归档：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ShaiHulud.zip`）
