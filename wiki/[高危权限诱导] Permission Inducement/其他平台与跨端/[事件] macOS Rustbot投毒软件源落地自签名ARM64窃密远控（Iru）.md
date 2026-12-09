# [事件] macOS Rustbot投毒软件源落地自签名ARM64窃密远控（Iru）

* **攻击类型**：开源软件供应链投毒与跨平台窃密远控（构建期静默投递）
* **活跃时间与地区**：2026-08-20 在 crates.io 投放并存活约 2 小时后下架（Iru 于 2026-09-03 发布 macOS 专项分析；Nextron Systems 首报，Wiz、Socket、StepSecurity 与 Rust Security Response Team 联合披露） · 面向全球 Rust 开发者与 CI/CD 环境 · 定量暴露面：受投毒核心包 `arrayref` 覆盖超三分之一（>1/3）受测环境及四分之三（3/4）的 Rust 环境，个体受害数未确认；Iru 评估高置信度关联朝鲜背景威胁集群，低置信度关联 Sapphire Sleet
* **涉事软件与样本**：恶意家族 `Rustbot`（macOS ARM64 自签名 Mach-O 远控，约 3.07 MB，无有效 Apple Developer Team ID）；被劫持 crates.io 依赖包 `arrayref@0.3.10`、`internment@0.8.7`、`append-only-vec@0.1.9`（原维护者 `droundy` 账号疑遭入侵，上一安全版 `0.3.9`/`0.8.6`/`0.1.8`）；投毒/仿冒依赖包 `proc-macro1`、`proc-macro-en`、`aovine`、`arone`、`aronenao`、`tinymember`（仿冒账号 `dtolney`，伪造邮箱 `rchaitm@gmail[.]com`）；落盘路径 `/tmp/rust-setup`（远端名 `rust-crate_0.4.0`/`t_rust_arm64`）；关键 SHA-256：macOS ARM64 `74d3447e7cf99c99ea01a16332ec27432dfb0f491e10e67cd118065a60483306`、macOS x86_64 `c9561a3b00a0fa38b7772675d987f84bd429c55cd024fc08a98245c2d1632848`、Linux x86_64 `408ef22050ffc5a67e005802809026b29f297a8019f8fda91a2afa8e877ba434`、Windows `492f2ab86f8d8911adc79c10ec1541704f5311d207d9d799b0d2a57fcc6a4391`、加载器 `build.rs` `cb7778eb6dda91028abf087eb7c3553f981a67e756769507d348e8c201805568`；主要基础设施 `23.254.165[.]112`、`23.254.167[.]107`、`hwsrv-798836.hostwindsdns[.]com`（第三方另报 `23.254.167[.]216`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：软件源账号接管与版本撤回诱导升级

* **行为序列与强迫交互**：
  1. 2026-08-20，攻击者利用疑似遭入侵的维护者账号向官方 crates.io 发布三个高频基础库的恶意版本，并引入由仿冒账号发布的构建期依赖 `proc-macro1`。
  2. 攻击者主动撤回（yank）此前稳定版本，迫使自动依赖解析器将受影响项目指向含毒版本；恶意包约 2 小时后被官方移除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（攻击依托官方仓库依赖更新与自动化版本解析，未采用图形化诱导弹窗）。

#### 阶段 2：编译构建自动触发与二阶段投递

* **行为序列与强迫交互**：
  1. 开发者工作站或 CI/CD 构建节点在窗口期内执行 `cargo build` 时，包管理器自动拉取恶意依赖并触发其 `build.rs` 构建脚本。
  2. 构建脚本还原远端投递地址并绕过 TLS 证书校验，识别主机操作系统与 CPU 架构（如 macOS ARM64）后下载对应二阶段二进制至 `/tmp/rust-setup` 并以 C2 地址为参数启动，除正常编译外无需任何用户交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Iru 披露的 Rustbot 在 macOS 端的供应链编译投递与回连时序图](../../assets/report_screenshots/p1_perm/www-iru-com-3b0da59c5e_a1a2f6d6.png)

#### 阶段 3：配置解密与 LaunchAgent 持久化驻留

* **行为序列与强迫交互**：
  1. 二阶段自签名 Mach-O 启动后解密内嵌配置块，获取 C2 地址、1 分钟心跳周期与采集目标清单，并对分析环境进行筛查。
  2. 恶意程序在用户级 LaunchAgents 目录下建立自启动项，确保系统重启后持续驻留运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：定向凭据侦察与加密通道回传

* **行为序列与强迫交互**：
  1. 载荷围绕非人类身份凭据与开发资产实施主机侧写与目录读取，重点覆盖云与基础设施凭据（AWS、SSH、Kubernetes）、加密货币钱包、开发与协作工具数据及 Chromium 系浏览器配置。
  2. 根据公开分析，该阶段仅盘点浏览器登录源、用户名与扩展标识，尚未确认对已存密码实施解密。
  3. 采集结果经加密 HTTPS 通道周期性回传至 C2，并支持接收远端控制任务；当主 C2 不可达时回退至 `.com` 域名生成算法（DGA，分析时未见注册）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制与签名特征**：macOS ARM64 样本为约 3.07 MB 的原生自签名 Mach-O 可执行文件，缺少有效 Apple Developer Team ID，仅动态链接 `/usr/lib/libSystem.B.dylib` 与 `/usr/lib/libiconv.2.dylib`。
* **配置解密与任务鉴权实现缺陷**：内嵌配置使用 AES-128-GCM 加密，采用硬编码密钥字符串 `"i am botking"`（可作为高置信度静态检测依据）；远端任务下发支持终止、重配、持久化与脚本执行四类操作，原设计依托 RSA-2048 非对称签名保障操作者独占控制，但样本错误打包了私钥，致使任务鉴权完整性失效。
* **高阶行为归类与防御要点**：整体涵盖供应链投毒、持久化驻留与凭据窃取/命令控制三类高阶战术；建议通过锁定 `Cargo.lock`、审查构建阶段异常外连及监控编译子进程落地无 Team ID 二进制与注册 LaunchAgent 进行阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Iru (2026-09-03) — Rustbot: The macOS Malware Used in the Latest Rust Supply Chain Attack](https://www.iru.com/blog/rustbot-macos-malware)
* 本地真实样本总库归档（SHA-256 `c9561a3b00a0fa38b7772675d987f84bd429c55cd024fc08a98245c2d1632848`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_c9561a3b00a0fa38b7772675d987f84bd429c55cd024fc08a98245c2d1632848.zip`
