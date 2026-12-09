# [事件] macOS Quarantine隔离机制与偏好设置面板免弹窗加载绕过（TheEvilBit）

* **攻击类型**：高危权限诱导 · Gatekeeper 隔离策略边界规避与扩展插件免弹窗加载
* **活跃时间与地区**：2021-06-29 公开披露 · 全球 macOS 平台安全研究案例（验证环境包含 macOS Big Sur；Apple 将相关行为归类为预期设计而非漏洞，原文未披露实际受害规模或金额）
* **涉事软件与样本**：macOS 系统组件 `Quarantine.kext` 与 `syspolicyd`（`/usr/libexec/syspolicyd`）；涉及用户目录扩展加载路径与系统 XPC 加载服务，包括偏好设置面板（`~/Library/PreferencePanes`，经 `legacyLoader-x86_64` 加载）、屏保（`~/Library/Screen Saver`，经 `legacyScreenSaver` 加载）与取色器（`~/Library/ColorPickers`，经 `LegacyExternalColorPickerService-x86_64` 加载）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工引导下载与目录放置

* **行为序列与强迫交互**：
  1. 攻击者准备伪装为系统偏好设置扩展、屏保或取色器插件的已公证（或旧证书签名）组件，或将未签名外部模块与已公证宿主应用一同打包分发。
  2. 诱导用户不通过常规双击安装流程，而是直接将插件拖放或复制至对应用户库目录（如偏好设置、屏保或取色器路径），或覆盖既有应用内的框架文件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 伪装系统偏好设置面板、屏幕保护程序或系统取色器等实用扩展，引导用户手动将插件文件拖放至指定用户配置目录，以规避双击安装时的常规系统安全提示。

#### 阶段 2：规避 Gatekeeper 首次运行拦截弹窗

* **行为序列与强迫交互**：
  1. 在常规场景下，宿主进程通过标准 `dlopen` 加载带有隔离属性且未签名的外部模块时，系统会弹出“无法验证开发者”的 Gatekeeper 拦截警告并拒绝加载。
  2. 然而在两类替代路径中系统不会触发首次运行拦截弹窗：一是通过内存映射方式加载外部镜像以绕开内核隔离挂钩；二是利用系统对共享库及扩展包“免首次启动提示”的策略，直接放行已公证或旧证书签名的隔离插件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：常规 dlopen 加载未签名隔离模块时触发的 macOS Gatekeeper 阻断提示，对比凸显内存映射与共享库加载路径绕过首次运行告警的行为差异](../../assets/report_screenshots/p1_perm/theevilbit-github-io-29b6a9f689_45cf6a3f.png)

#### 阶段 3：借系统设置或常规应用触发无感加载

* **行为序列与强迫交互**：
  1. 当用户在系统偏好设置中点选对应面板或屏保，或启动任意会加载系统取色器的合法应用（如 Pages）时，系统内置的兼容 XPC 加载服务自动载入用户目录中的目标扩展。
  2. 整个加载与初始化过程不出现任何面向互联网下载文件的首次运行确认对话框。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默执行与防御关注点

* **行为序列与强迫交互**：
  1. 目标扩展或外部模块在宿主或系统加载服务进程内静默执行，实现低感知的代码运行与驻留。
  2. 端侧治理需重点覆盖用户目录扩展路径的新增写入审计与非标准动态加载监控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`Quarantine.kext` 挂钩边界差异**：静态符号分析显示，`Quarantine.kext` 依托 MAC 策略框架挂钩进程执行与文件操作事件，但未对内存映射类调用部署对应检查挂钩；因此通过内存镜像映射方式加载外部未签名隔离模块可绕开常规 `dlopen` 触发的 Gatekeeper 阻断。
* **`syspolicyd` 共享库免首次弹窗机制**：对 `/usr/libexec/syspolicyd` 中 `determineGatekeeperEvaluationTypeForTarget:withResponsibleTarget:` 方法的逆向表明，当策略评估由共享库加载触发（`triggeredByLibraryLoad`）时，系统明确遵循 `"Library loads never require a first launch prompt."` 策略。除近期签名但未公证或完全未签名的模块外，已公证或早期证书签名的动态库与插件包均会在无弹窗状态下获准加载。
* **防御缓解方向**：持续监控 `~/Library/PreferencePanes`、`~/Library/Screen Saver` 与 `~/Library/ColorPickers` 等用户扩展目录的落盘变化，结合文件隔离属性与加载父进程上下文识别异常扩展载入。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TheEvilBit (2021-06-29) — GateKeeper Not a Bypass (Quarantine.kext & PreferencePanes)](https://theevilbit.github.io/posts/gatekeeper_not_a_bypass)
