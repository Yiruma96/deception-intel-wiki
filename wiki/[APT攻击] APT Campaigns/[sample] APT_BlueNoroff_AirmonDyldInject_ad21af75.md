# [sample] APT_BlueNoroff_AirmonDyldInject_ad21af75（BlueNoroff macOS 套件内层组件 baseapp-icloud 实样剖析）

* **攻击类型**：APT 定向渗透（macOS）· 多组件攻击套件内层 Mach-O 载荷（所属归档关联动态库注入、系统级密码弹窗诱骗及权限扩张）
* **活跃时间与地区**：Objective-See 公开归档收录；归属朝鲜 BlueNoroff 组织针对加密货币与金融目标的 macOS 定向攻击行动（单包实样档案，原文未披露具体发案数与涉案金额）
* **涉事软件与样本**：
  * **外层归档套件**：`BlueNoroff.zip`（归档 SHA-256 `e51c5a004709042669970d8bfe77025d6e14ae4189ec647a3338d8009a3503ab`，体积 `20,348,655` 字节，含 12 个成员：`airmond-ad21af758af28b7675c55e64bf5a9b3318f286e4963ff72470a311c2e18f42ff`、`baseapp-icloud-2e30c9e3...`、`cloudkit-2e30c9e3...`、`zoom-sdk-support-applescript-1ddef717...`、`telegram2-14e9bb6d...`、`keyboardd-432c720a...`、`readme.txt` 等）
  * **本篇落盘实样**：`baseapp-icloud`（`165,616` 字节，Universal Fat Mach-O `x86_64` + `arm64`，Ad-Hoc 临时签名 `signing_id=base-5555494494eb18274d9b3c6692a6f3dbb621af1e`，权限声明含 `com.apple.application-identifier` 与 `com.apple.security.get-task-allow`）
  * **原档案关联套件标识**：`InjectWithDyldAmd64-555549447f98eb9aab473e57973f4748108c78d4`（属套件级关联描述，未在 `2e30c9e3` 单体二进制字节中检出）
  * **恶意家族**：`BlueNoroff`
  * **落盘主载荷 SHA-256**：`2e30c9e3f0324011eb983eef31d82a1ca2d47bbd13a6d32d9e11cb89392af23d`（原档案关联的 `airmond` 成员 SHA-256 为 `ad21af758af28b7675c55e64bf5a9b3318f286e4963ff72470a311c2e18f42ff`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/BlueNoroff_2e30c9e3f032_BlueNoroff.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/BlueNoroff_2e30c9e3f0324011.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：套件投递与组件命名伪装

* **行为序列与强迫交互**：
  1. 攻击者面向特定加密金融/风投目标投递 `BlueNoroff.zip` 多组件 macOS 攻击套件。
  2. 套件内部成员广泛采用苹果系统服务与常用软件名称进行伪装（如 `baseapp-icloud`、`cloudkit`、`zoom-sdk-support-applescript`、`telegram2`、`keyboardd`），降低安全审查与用户戒心。
* **真实诱骗原话 / 界面文案**：原文未披露外部投递邮件或聊天诱骗话术。

#### 阶段 2：Gatekeeper 绕过与定时调度初始化

* **行为序列与强迫交互**：
  1. 落盘实样 `baseapp-icloud`（`2e30c9e3...`）为未公证的 Ad-Hoc 临时签名 Universal Fat 二进制，在缺乏合法 Developer ID 公证的情况下需依赖诱导用户右键打开绕过 Gatekeeper 拦截。
  2. 程序携带 `com.apple.security.get-task-allow` 调试权限，并通过 Objective-C 定时器方法 `scheduledTimerWithTimeInterval:repeats:block:` 实现延迟触发与周期调度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体操作引导文案。

#### 阶段 3：同套件协同诱骗与系统权限扩张

* **行为序列与强迫交互**：
  1. `baseapp-icloud` 二进制本体无独立图形界面窗口，亦无明文提示弹窗字符串。
  2. 依据 `BlueNoroff.zip` 套件整体分析档案，套件其他组件结合 `osascript` 弹出伪造系统密码输入框，并推动安装根证书与获取辅助功能、屏幕录制等高危系统权限，实现跨进程权限接管。
* **真实诱骗原话 / 界面文案**：原文未披露具体弹窗文本（`baseapp-icloud` 静态字节不含明文 UI 文案）。

#### 阶段 4：跨进程通信与长期驻留窃密

* **行为序列与强迫交互**：
  1. `baseapp-icloud` 链接 `libswiftXPC`、`libswiftIOKit` 与 `libswiftDispatch` 框架，用于进程间通信与底层硬件/系统状态交互。
  2. 在 `BlueNoroff.zip` 套件协同层面，涵盖动态库注入、截屏与键盘监听、代理劫持及浏览器/加密钱包数据窃取等功能模块（`baseapp-icloud` 单体二进制内未明文暴露具体 C2 域名与落地路径）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制形态与签名配置**：实测落盘文件 `baseapp-icloud` 体积 `165,616` 字节，Magic 头为 `cafebabe00000002`（Universal Fat Mach-O，支持 `x86_64` 与 `arm64` 架构）；`code_sig` 为 Ad-Hoc 临时签名（`signing_id=base-5555494494eb18274d9b3c6692a6f3dbb621af1e`），Entitlements 含 `com.apple.application-identifier` 与 `com.apple.security.get-task-allow`。
* **运行时与导入符号边界**：采用 Swift 运行时并链接 `libswiftXPC`、`libswiftIOKit`、`libswiftDispatch`；Objective-C 方法列表包含 `scheduledTimerWithTimeInterval:repeats:block:`；基础符号见 `__swift_stdlib_operatingSystemVersion` 与 `pthread_mutexattr_*` 同步原语，二进制内明文 URL、证书字符串及高价值字符串均为空，核心能力依赖同套件其它组件及运行时注入机制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * （本篇为本地单包实样剖析，关联母事件档案：`[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS.md`）
* **真实下载样本**：
  * **来源池**：`ObjectiveSee_Local`
  * **落盘二进制 SHA-256**：`2e30c9e3f0324011eb983eef31d82a1ca2d47bbd13a6d32d9e11cb89392af23d`（所属外层归档 `BlueNoroff.zip` SHA-256：`e51c5a004709042669970d8bfe77025d6e14ae4189ec647a3338d8009a3503ab`）
  * **本地样本总库路径**：
    * `样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/BlueNoroff_2e30c9e3f032_BlueNoroff.zip`
    * `样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/BlueNoroff_2e30c9e3f0324011.bin`
  * **本地归档实测路径**：[2e30c9e3_baseapp-icloud](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ad21af758af28b76/inner_extracted/2e30c9e3_baseapp-icloud-2e30c9e3f0324011eb983eef31d82a1ca2d47bbd13a6d32d9e11cb89392af23d)
