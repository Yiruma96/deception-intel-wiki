# [事件] macOS V8快照篡改绕过代码签名植入Signal与1Password后门（TrailOfBits）

* **攻击类型**：防御规避（Defense Evasion）与持久化（Persistence） · Electron/Chromium V8 堆快照完整性校验绕过与合法应用后门植入
* **活跃时间与地区**：2025-09-03 由 Trail of Bits 公开披露 · 影响 macOS 与 Windows 平台广泛部署的 Electron 桌面应用及 Chromium 内核浏览器 · 漏洞编号 `CVE-2025-55305`（Electron 框架级修复；1Password 已于 `v8.11.8-40` 修复）
* **涉事软件与样本**：受影响框架为 Electron（含已启用 ASAR 完整性校验开关的应用）与 Chromium 衍生浏览器 · 验证目标涵盖 Signal、1Password、Slack 与 Google Chrome · 关键目标文件：应用包内 `v8_context_snapshot.bin` 快照文件

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定位用户可写路径中的高敏 Electron 应用

* **行为序列与强迫交互**：
  1. 具备本地文件系统写入权限的攻击者无需提权，即可扫描部署在用户可写安装路径（如 macOS `/Applications` 在特定权限配置下，或 Windows `%AppData%\Local`）中的 Signal、1Password、Slack、Chrome 等高价值桌面客户端。
  2. 即便目标应用已显式启用 `EnableEmbeddedAsarIntegrityValidation` 与 `OnlyLoadAppFromAsar` 两项 Electron 安全开关（Fuses），其随包加载的 V8 堆快照仍处于完整性校验覆盖之外。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：通过 Electron Fuses 工具核验 Slack.app 已开启 ASAR 完整性校验与强制 ASAR 加载开关](../assets/report_screenshots/p1_perm/blog-trailofbits-com-9551ebe43d_939368a7.png)

#### 阶段 2：替换未受校验的 V8 堆快照文件

* **行为序列与强迫交互**：
  1. 攻击者使用预先构造的 V8 上下文堆快照覆盖目标应用目录内的合法 `v8_context_snapshot.bin` 文件，在快照初始化状态中覆写应用高频调用的 JavaScript 内置函数作为触发跳板。
  2. 由于堆快照在操作系统层面不被视为独立可执行二进制，修改过程不会破坏操作系统代码签名校验，也不会触发旧版 Electron 的 ASAR 完整性告警。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：借正常启动静默激活后门并继承高敏权限

* **行为序列与强迫交互**：
  1. 受害者照常打开官方原版客户端（零异常弹窗、零签名拦截），Chromium/Electron 为加速启动将篡改后的 V8 快照直接反序列化至各 V8 Isolate 内存空间。
  2. 当应用主进程或渲染进程调用被覆写的内置对象时，植入逻辑自动在受信任的合法进程上下文中执行，可进一步访问 Node.js 底层能力或捕获用户输入，并在免新增权限弹窗的前提下继承原应用已获授权的系统与数据访问边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **完整性校验盲区机理**：
  * Electron 通过 `EnableEmbeddedAsarIntegrityValidation` 与 `OnlyLoadAppFromAsar` 保障应用打包脚本的字节级完整，但未将 Chromium 用于加速引擎初始化的 V8 堆快照视作可执行代码资产；同样，Chromium 原生亦未对堆快照做运行时完整性校验。
  * 在反序列化阶段，快照虽不直接执行脚本，但其中预置的全局内置函数状态可被持久化改写，借由不同 Isolate 间的运行时对象差异即可区分主进程与渲染进程上下文，进而突破内容安全策略（CSP）或上下文隔离边界。
* **缓解与防御方向**：
  * Electron 维护团队已通过 `CVE-2025-55305` 将 V8 快照纳入完整性保护范围，1Password（`v8.11.8-40`）、Signal 与 Slack 均已响应修复；Chromium 衍生项目应参照引入快照完整性校验，端侧安全监控需重点告警非官方更新进程对应用包内运行时快照文件的写入与替换行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Trail of Bits (2025-09-03) — Subverting Code Integrity Checks to Locally Backdoor Signal, 1Password, Slack, and More](https://blog.trailofbits.com/2025/09/03/subverting-code-integrity-checks-to-locally-backdoor-signal-1password-slack-and-more)
