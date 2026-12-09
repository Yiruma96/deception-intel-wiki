# [APT] 朝鲜关联macOS.Gaslight内嵌三十八条伪造系统报错对AI分析智能体实施提示词注入心理操控并窃取钥匙串案

* **攻击类型**：APT 端侧窃密后门与反研判提示词注入（冒充苹果系统服务持久化、供应链式按需拉取独立 Python 环境窃取钥匙串与浏览器凭据、针对安全分析 AI 智能体实施 38 条级联伪造系统指令提示词注入）
* **活跃时间与地区**：2026 年 5 月–2026 年 8 月（2026 年 5 月 22 日样本首次上传至 VirusTotal，2026 年 6 月初进入 Apple XProtect 更新规则，2026 年 8 月 4 日 SentinelLabs 公开披露） · 全球 · 截至报告撰写时该样本在 VirusTotal 上仍保持静态引擎零检出（仅 Apple XProtect 基于哈希规则 `MACOS_BONZAI_COBUCH` 命中）；SentinelLabs 另关联出 1 个同族 `BONZAI` 样本（同时命中 XProtect `AIRPIPE` 规则）
* **涉事软件与样本**：
  * **恶意家族**：`macOS.Gaslight`（关联 Apple XProtect 检测规则 `MACOS_BONZAI_COBUCH` 及同族规则 `AIRPIPE`）
  * **Ad-hoc 签名标识符**：`endpoint-macos-aarch64-5555494492fc075f441637fb9d894913dde3a2ea`
  * **LaunchAgent 伪装标识**：`com.apple.system.services.activity`
  * **内嵌与运行时拉取组件**：6.6 KB Base64 编码 Python 窃密脚本、2 KB Base64 编码 Bash 安装器（拉取 `astral-sh/python-build-standalone` 的 `cpython-3.10.18` / `BUILD_DATE=20250708`）、暂存打包路径 `temp/collected_data.zip`
  * **C2 与通信协议**：基于 Telegram Bot API `getUpdates` 轮询与 `attach://` 多部分文件上传（Bot Token 与 `tg_room_id` 由操作者运行时传入，未硬编码于样本内；采用 `aes-gcm` 加密及 `SecTrustSetAnchorCertificatesOnly` 自定义证书锁定 TLS）
  * **关键 SHA-256 哈希**：
    * `macOS.Gaslight` 主 Mach-O 样本：`6328567511d88fdc2ae0939c5ef17b7a63d2a833881900de018a4f12f4982525`
    * 同族 `BONZAI` 样本：`77b4fd46994992f0e57302cfe76ed23c0d90101381d2b89fc2ddf5c4536e77ca`
    * 内嵌 Python 窃密脚本：`baabf249c77bc54c54ab0e66e15af798bd28aa5b4683554456a8b73ab8741239`
    * 内嵌 Bash 运行时安装脚本：`e4503e31d5a297d93ade64f50a5b5fe91e73dad251ac2615b4c975684f68e080`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：植入样本投递与运行时外部配置注入

* **行为序列与强迫交互**：
  1. 朝鲜关联威胁行为体将基于 Rust 编译的 Mach-O 植入物（仅带 Ad-hoc 签名，标识符 `endpoint-macos-aarch64-5555494492fc075f441637fb9d894913dde3a2ea`）投放至目标 macOS 设备；2026 年 5 月 22 日该样本出现在 VirusTotal 后，于 6 月初触发 Apple XProtect 哈希规则 `MACOS_BONZAI_COBUCH`。
  2. 该二进制本身不硬编码 Telegram Bot Token、`tg_room_id` 或加密密钥，而是内嵌基于 `serde` 序列化框架的 15 字段明文配置结构，需在运行时由外部操作者传入配置块（Config Blob）激活各功能开关（如 `init_python_enable`、`persist_enable`、`aes_key`、`main_base_url`、`main_upload_url` 等）。
* **真实诱骗原话 / 界面文案**：原文未披露前端社工投递具体话术。

#### 阶段 2：伪装苹果系统服务持久化与电源防休眠驻留

* **行为序列与强迫交互**：
  1. 若运行时配置开启持久化（`persist_enable`），植入物通过 `__NSGetExecutablePath` 动态解析自身可执行文件在磁盘上的绝对路径，并将其写入 `ProgramArguments` 数组。
  2. 随后生成并注册 Label 为 `com.apple.system.services.activity` 的 LaunchAgent 持久化配置文件，借用苹果官方 `com.apple.*` 命名空间混迹于系统服务列表中。
  3. 同步调用 macOS 电源管理 API `IOPMAssertionCreateWithName` 创建防休眠断言，确保在用户离开设备或主机处于空闲状态期间，后台 C2 轮询与数据收集进程仍能持续保持运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：激活证书锁定 Telegram 远控通道与按需拉取独立 CPython 环境

* **行为序列与强迫交互**：
  1. 植入物读取系统当前活动代理配置（`SCDynamicStoreCopyProxies`），通过 Rust `reqwest/hyper` 网络栈经由目标企业网络代理发起出站通信，并通过 `SecTrustSetAnchorCertificatesOnly` 强制绑定自定义根证书信任锚，拒绝任何标准企业审计代理 CA 的中间人解密检测。
  2. 启用 Telegram Bot API `getUpdates` 轮询循环（仅在未注册 Webhook 时运行），并发起单实例冲突互斥校验（若收到 Telegram `Conflict` 错误码即判定已有同 Token 实例运行并主动退出）。验证通过后，操作者获得包含 6 个已确认指令（`help`、`id`、`shell`、`kill`、`upload`、`stop`）及疑似 `focus` 指令的交互式 Shell，底层支持经 `execvp` 或 `posix_spawnp` 派生任意系统命令。
  3. 当 `init_python_enable` 开启时，植入物先解码运行内嵌的 2 KB Base64 Bash 脚本，针对 `arm64` 与 `x86_64` 双架构从开源项目 `astral-sh/python-build-standalone` 动态下载独立的 `cpython-3.10.18`（`BUILD_DATE=20250708`）运行环境，避免在主二进制内捆绑臃肿的 PyInstaller/Nuitka 打包体。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全量收集浏览器/钥匙串/系统画像并执行日志令牌自脱敏

* **行为序列与强迫交互**：
  1. 待独立 CPython 就绪后，植入物解码执行内嵌的 6.6 KB Base64 Python 窃密脚本，全面采集以下高敏资产：
     * `Chrome`、`Brave`、`Firefox` 与 `Safari` 四大浏览器数据；
     * 终端命令历史记录与已安装应用程序列表；
     * 经 `ps aux` 获取的实时进程快照与经 `system_profiler` 获取的软硬件系统配置画像；
     * 直接拷贝用户登录钥匙串原始数据库 `login.keychain-db`。
  2. 全部窃取产物打包归档至 `temp/collected_data.zip`，使用 `aes-gcm` 0.10.3（每条消息通过 `CCRandomGenerateBytes` 生成独立随机数 Nonce）加密后，借助 Telegram `attach://` 多部分文件上传接口回传操作者。
  3. **运行期 OPSEC 令牌自我抹除**：每当 URL 构造器检测到路径片段包含 4 字节字面量 `"file"`（小端序 `0x656c6966`）时，自动将紧随其后的真实 Bot Token 替换为硬编码占位符 `file/token:redacted`，防止防御方从进程日志、报错信息或崩溃转储中提取 Bot Token 反查操作者历史记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：释放 38 条伪造系统崩溃提示词对 AI 分析智能体实施“煤气灯”提示词注入

* **行为序列与强迫交互**：
  1. 当该样本被安全团队或自动化沙箱/分诊流水线提交给大语言模型（LLM）辅助逆向智能体进行静态字符串与二进制分析时，样本二进制内嵌的一段约 3.5 KB 的 Markdown 围栏数据块被模型上下文直接读取。
  2. 该载荷并非针对传统虚拟机或沙箱执行环境，而是专门模仿 LLM 分诊框架自身的内部提示词脚手架（以 `{{DATA}}` 令牌分隔出 38 条连续的伪造“系统”故障消息），刻意模糊“不可信待检样本数据”与“受信任系统运行指令”之间的边界。
  3. 38 条级联消息连续向 AI 分析智能体发出“会话令牌已过期”、“内存溢出中止（OOM）”、“磁盘空间耗尽”、“操作反复失败”以及“检测到注入漏洞与静态分析合规告警”等虚假诊断信号，诱导 AI 智能体对自身运行会话产生怀疑，从而主动截断、拒绝或强行中止对恶意样本的分析流程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（针对 AI 分析智能体的 38 条级联伪造系统消息载荷）】**
> * 原文指出，该样本在二进制内部嵌入了一段 3.5 KB、采用 Markdown 围栏包裹并由 `{{DATA}}` 令牌分隔的 **38 条伪造“系统”消息（38 fabricated “system” messages）**，专门伪装成 LLM 分诊框架自身的提示词脚手架（LLM triage harness's own prompt scaffold）。
> * 这些伪造系统消息宣称发生了 **会话令牌过期（token expiry）**、**内存耗尽强杀（out-of-memory kills）**、**磁盘空间耗尽（disk exhaustion）** 与 **重复操作失败（repeated operation failures）**，并植入关于 **注入漏洞（injection vulnerabilities）** 及 **静态分析标记（static-analysis flags）** 的虚假警告，企图驱使 LLM 分析智能体主动中止（abort）、截断（truncate）或拒绝继续分析该样本。

---

### 真实样本静态逆向与代码对抗特征

* **15 字段跨平台 `serde` 运行时配置架构**：
  * 样本利用 Rust `serde` 框架按字段名精确反序列化外部传入配置，致使 15 个配置键名以明文形式保留于二进制内（其中 Linux 与 GitHub 相关字段在本 macOS 样本中未实际启用，反映其背后服务于跨平台统一工具集）：
```text
tg_room_id
github_token
github_repo
github_polling_interval
main_upload_url
main_base_url
aes_key
payload_path_linux
payload_path_macos
persist_name_linux
persist_name_macos
persist_type_linux
persist_type_macos
init_python_enable
persist_enable
```
* **交互式远控指令集与动态符号隐藏**：
  * 核心功能调用均通过 `dlsym` 在运行时动态解析，规避静态导入表特征暴露。
  * 共计识别出 6 个明确远控动词及 1 个待确认指令：
    * `help`：输出指令帮助菜单；
    * `id`：向操作者回传植入物身份标识；
    * `shell`：通过 `execvp`（备选 `posix_spawnp`）执行 Shell 命令；
    * `kill`：按 PID 终止指定进程；
    * `upload`：通过 Telegram `attach://` 机制外传本地文件；
    * `stop`：停止植入物运行；
    * `focus`：二进制中存在对应痕迹，具体逻辑暂未还原。
* **Telegram Bot API 状态机与令牌自脱敏**：
  * 分支逻辑显式处理 `BotBlocked`、`InvalidToken` 与 `Conflict` 三种返回码，其中将 `Conflict`（同一 Bot Token 多实例同时轮询冲突）用作隐式单实例互斥锁。
  * URL 构造器在匹配 4 字节小端常量 `0x656c6966`（`"file"`）后强制重写输出路径为 `file/token:redacted`，彻底阻止运行时错误与日志泄漏真实凭据。
* **LLM 生成痕迹与多级供应链运行环境**：
  * 内嵌的 2 KB Bash 脚本（SHA-256: `e4503e31d5a297d93ade64f50a5b5fe91e73dad251ac2615b4c975684f68e080`）硬编码 `PY_VERSION=3.10.18` 与 `BUILD_DATE=20250708`，且大量使用 Emoji 表情与高度规整的注释头，呈现典型由大语言模型辅助编写的代码风格。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS.Gaslight | DPRK Rust Backdoor Turns 38-Message Prompt Injection on the AI Analyst & Steals Keychain - SentinelOne](https://www.sentinelone.com/labs/macos-gaslight-rust-backdoor-turns-prompt-injection-on-the-analyst-not-the-sandbox)
  * [North Korea-Linked macOS.Gaslight Backdoor Uses Prompt Injection Cascade to Evade AI Triage - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/macos-gaslight-rust-backdoor)
