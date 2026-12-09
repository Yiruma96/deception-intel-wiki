# [事件] macOS Terminal安装环境变量未清理致沙箱逃逸继承TCC（Wojciech）

* **攻击类型**：防御规避（Defense Evasion）与权限提升（Privilege Escalation） · macOS 应用沙箱逃逸及环境变量净化绕过
* **活跃时间与地区**：2020 年研究者首次发现 LaunchServices 跨沙箱传参机制 · 2022-11-18 由安全研究员 Wojciech Reguła 公开披露技术细节 · 影响未修复 `CVE-2022-26696` 的 macOS 终端（原文未披露在野统计数据）
* **涉事软件与样本**：macOS 系统组件 `Terminal.app`（核心类 `TTApplication`）与 LaunchServices 启动框架 · 漏洞编号 `CVE-2022-26696` · 演示载体为处于应用沙箱内的 Microsoft Word 宏文档（结合 JXA 后渗透框架演示）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：沙箱化宿主内的初始触发

* **行为序列与强迫交互**：
  1. 攻击载荷运行在受 macOS App Sandbox 约束的应用程序上下文中（如安全研究演示中启用宏的 Microsoft Word 文档或受限本地应用）。
  2. 借助 macOS 沙箱允许应用经由 LaunchServices 启动其他不受原沙箱配置继承约束的系统应用，并允许附带自定义环境变量的设计特性，准备跨应用上下文切换。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借系统安装环境标识绕过环境变量清理

* **行为序列与强迫交互**：
  1. 沙箱内应用通过系统启动接口拉起 `Terminal.app`，并在进程启动环境中注入特定的系统安装模式标记变量及受控路径变量。
  2. `Terminal.app` 启动初始化时检测到安装模式标记处于启用状态，因而跳过对常规敏感环境变量的默认清理流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：脱离应用沙箱并继承终端既有 TCC 权限

* **行为序列与强迫交互**：
  1. 未被清理的受控环境变量在 `Terminal.app` 进程上下文中被解析执行，使原本受限于应用沙箱的逻辑直接在无沙箱约束的终端进程内运行。
  2. 由于恶意逻辑运行于 `Terminal.app` 上下文，其顺带继承用户此前已授予终端应用的隐私保护（TCC）访问权限，构成高危越权风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心机制剖析（`Terminal.app` 逆向结论）**：
  * `Terminal.app` 的 `TTApplication` 类通过 `+isRunningInInstallEnvironment` 检查系统安装环境标识；在 `-init` 初始化逻辑中，仅当该方法返回否时才从进程环境中移除关键用户与路径变量（如 `HOME`、`USER`、`LOGNAME`、`PATH`、`SHELL`）。
  * 当外部沙箱应用经由 LaunchServices（如 `LSOpenURLsWithRole` 或系统打开命令）显式携带安装环境标记启动终端时，上述净化分支被绕过，形成由沙箱进程向非沙箱系统应用传递受控执行环境的逻辑缺陷。
* **修复与防御边界**：
  * Apple 已在 `CVE-2022-26696` 补丁中移除 `Terminal.app` 对安装环境标记变量的信任与响应逻辑，强制在初始化阶段清理不可信环境变量；端侧防御应同步限制办公软件宏执行并监控沙箱应用异常派生终端的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Wojciech Reguła (2022-11-18) — macOS Sandbox Escape Vulnerability via Terminal](https://wojciechregula.blog/post/macos-sandbox-escape-via-terminal)
