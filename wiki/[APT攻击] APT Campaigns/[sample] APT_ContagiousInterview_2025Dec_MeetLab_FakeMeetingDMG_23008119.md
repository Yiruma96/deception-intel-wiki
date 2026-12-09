# [sample] APT_ContagiousInterview_2025Dec_MeetLab_FakeMeetingDMG_23008119（假视频会议应用 MeetLab.dmg 伪造密码框窃取钥匙串与加密钱包分析）

* **攻击类型**：APT 假面试社工与凭据窃密 · 无公证 macOS DMG 侧载诱骗与 `osascript` 假系统密码弹窗
* **活跃时间与地区**：2025-12-10 首次捕获（MalwareBazaar 收录）；高度契合朝鲜关联威胁行动 `Contagious Interview` 针对 Web3 开发者与 macOS 工程师的假面试/假会议投毒剧本（原文未披露具体感染人数与涉案金额）。
* **涉事软件与样本**：
  * **恶意家族与归属行动**：`ContagiousInterview-MeetLab` / `Contagious Interview`（朝鲜关联社工战役）。
  * **伪装应用与交付体**：`MeetLab.dmg`（5,015,675 字节 HFS+ DMG 镜像，解压后 9,562,112 字节，包含 Finder 背景图、3 个 `x86_64`/`arm64` 双架构 Rust Mach-O 二进制及捆绑 bash 启动脚本；无 Apple 代码签名与公证）。
  * **窃密目标与高危能力**：`/Library/Keychains/login.keychain-db`、`Chrome Safe Storage`、`/Library/Application Support/Telegram Desktop/tdata`、`/Applications/Ledger Live.app` 与 `Trezor` 钱包数据、银行卡数据（`Cards.txt`）、本地 SQLite 数据库（`_sqlite3_open_v2` 等）、`osascript` 系统密码弹窗（`pers_password`）以及虚拟机探测（`is_vm` / `_sysctlbyname`）。
  * **实样哈希与本地样本总库路径**：
    * 核心 DMG SHA-256：`230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685`（归档包标注 SHA-256：`08abe40d521bf46d61a9afac6acef0aa81e85815868f4f44b0d6f1f7f623d8de`）。
    * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/ContagiousInterview-MeetLab_230081198d15_230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/ContagiousInterview-MeetLab_230081198d15ae14.dmg`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假面试情景接触与虚构会议客户端投递

* **行为序列与强迫交互**：
  1. 依照朝鲜 `Contagious Interview` 战役典型剧本，攻击者伪装成招聘面试官或项目投资人，与目标 Web3 开发者或 Mac 工程师约定线上视频面试。
  2. 在面试临近或时间压迫下，攻击者以常规视频软件故障为借口，引导受害者下载并挂载 5.02 MB 无公证镜像 `MeetLab.dmg`（通过频繁轮换虚构会议品牌名规避旧黑名单）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Contagious Interview 假面试剧本）】**
> * 假借面试官或投资人身份，声称「Zoom 故障请改用我们内部视频系统 MeetLab」，在时间压迫下诱导目标下载并打开虚构会议安装包。

*(注：上述招募话术与 `MeetLab` 交付名源自同族战役情报与归档记录，解包后的二进制明文字符串本身未包含面试官对话文本。)*

#### 阶段 2：DMG 拖拽伪装与无签名/无公证启动绕过

* **行为序列与强迫交互**：
  1. 受害者双击挂载 `MeetLab.dmg` 后，镜像内配置有可视化 Finder 背景图（`has_bg_image=true`），呈现常规软件拖拽安装外观以降低戒心。
  2. 镜像内嵌 bash 启动脚本在内部明确绕开 Apple 官方代码签名与公证流程，配合诱导用户手动放行（「右键仍要打开」等 Gatekeeper 绕过方式）直接启动未签名主程序。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段向用户展示的外部引导文案（捆绑 bash 脚本内部明文说明「不使用 Apple 官方代码签名或公证」启动应用）。

#### 阶段 3：`osascript` 假系统密码弹窗诱导输入登录凭据

* **行为序列与强迫交互**：
  1. 镜像内由 Rust 编写的载荷组件（`osascript-esrc/main.rs`）通过调用系统 `osascript` 弹出索要管理员/开机密码的交互窗口。
  2. 弹窗以「正在安装/请勿关闭窗口」的等待提示向受害者施压，诱使其输入系统登录密码（对应字段 `pers_password`）。
* **真实诱骗原话 / 界面文案**：

> **【实测样本 `osascript` 组件提示与状态字符串】**
> * `"Opened ask window"` / `"Get pwd:"`
> * `"Please don't close the window until the installation is complete"`（直译：「在安装完成前请勿关闭此窗口」）

#### 阶段 4：虚拟机环境探测、全盘高敏凭据遍历与打包回传

* **行为序列与强迫交互**：
  1. 内部 Mach-O 调用 `_sysctlbyname` 并结合 `is_vm` 逻辑检测运行环境是否为虚拟机或沙箱分析环境。
  2. 通过 `_posix_spawnp` 拉起子进程，并调用 `_sqlite3_open_v2`、`_sqlite3_prepare_v2`、`_sqlite3_column_text` 与 `_sqlite3_step` 遍历本地 SQLite 数据库（覆盖浏览器凭据、Cookie 及即时通讯会话），同时直接靶向 `/Library/Keychains/login.keychain-db`、`Chrome Safe Storage`、`/Library/Application Support/Telegram Desktop/tdata`、`/Applications/Ledger Live.app` 与 `Trezor` 钱包数据。
  3. 窃取数据被暂存至 `/Documents/temp_data/{Cards.txt, Wallets/, Keychain/}` 目录，附带 `log_id` 与 `ipgeo` 地理标记后压缩为 zip 归档准备外传（静态字符串中未明文硬编码外传目标 URL）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 容器与 Rust 双架构载荷特征**：
  * HFS+ DMG（5,015,675 字节，解压后 9,562,112 字节，`has_bg_image=true`），解包含 3 个无签名、无 Entitlements 的 `x86_64`/`arm64` 双架构 Mach-O 与 bash 启动脚本；明文可见 `index.crates.io` 的 Rust 依赖路径。
* **`osascript` 密码诱骗与窃密路径字符串锚点**：
  * 弹窗控制与状态串：`osascript-esrc/main.rs`、`"Opened ask window"`、`"Get pwd:"`、`"Please don't close the window until the installation is complete"`、`pers_password`
  * 凭据与钱包目标路径：`/Library/Keychains/login.keychain-db`、`Chrome Safe Storage`、`/Library/Application Support/Telegram Desktop/tdata`、`/Applications/Ledger Live.app`、`Trezor`
  * 暂存与遥测字段：`/Documents/temp_data/{Cards.txt,Wallets/,Keychain/}`、`is_vm`、`log_id`、`ipgeo`
* **关键导入符号与框架**：
  * 进程拉起：`_posix_spawnp`、`_posix_spawn_file_actions_init`、`_posix_spawn_file_actions_adddup2`、`_posix_spawn_file_actions_destroy`
  * 本地库遍历：`_sqlite3_open_v2`、`_sqlite3_prepare_v2`、`_sqlite3_column_text`、`_sqlite3_step`
  * 环境探测与系统框架：`_sysctlbyname`、`Security` 框架

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部抓取网页报告（样本来源池：`MalwareBazaar_MacLocal`；关联母事件档案：`wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md`）。
* **真实下载样本**：
  * `ContagiousInterview-MeetLab` `MeetLab.dmg`（来源池：`MalwareBazaar_MacLocal` · 首次捕获：`2025-12-10`）
    * 完整 SHA-256：`230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685`（归档包标注 SHA-256：`08abe40d521bf46d61a9afac6acef0aa81e85815868f4f44b0d6f1f7f623d8de`）
    * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/ContagiousInterview-MeetLab_230081198d15_230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/ContagiousInterview-MeetLab_230081198d15ae14.dmg`
    * 本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/230081198d15ae14/230081198d15ae14d9eaae5339298a1879555b232732bbfd48418a38b8b65685.dmg`
