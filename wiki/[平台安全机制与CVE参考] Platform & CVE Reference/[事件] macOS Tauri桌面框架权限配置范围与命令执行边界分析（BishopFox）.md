# [事件] macOS Tauri桌面框架权限配置范围与命令执行边界分析（BishopFox）

* **攻击类型**：高危权限边界滥用 · 跨平台桌面框架权限配置过宽与渲染层脚本注入链（Tauri）
* **活跃时间与地区**：2026-03-03（Bishop Fox 公开研究报告） · 全球 macOS（及 Windows/Linux）Tauri 桌面应用生态 · 报告提及 Tauri 在 GitHub 获得超 101,000 星标，未披露具体在野感染量与涉案金额
* **涉事软件与样本**：涉事桌面框架为 `Tauri`（Rust 后端 + 系统原生 WebView，macOS 端使用 WebKit）；核心权限配置文件涵盖 `tauri.conf.json`、`tauri.macos.conf.json`、`tauri.conf.json5`、`Tauri.toml`、`Tauri.macos.toml` 等；报告以一款匿名化处理的开源 Markdown 编辑器作为配置风险案例。原文未披露真实在野恶意家族、包名或哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：框架识别与宽泛权限配置暴露

* **行为序列与强迫交互**：
  1. Tauri 以轻量、Rust 内存安全与配置白名单模型替代 Electron，但其端侧安全边界高度依赖开发者对 `tauri.conf.json` / `tauri.macos.conf.json` 等权限配置的准确收敛。
  2. 在闭源 macOS 应用中可通过二进制特征识别 Tauri 框架；若应用配置同时开启文件写入、宽泛目录作用域（如 `$APP/*`）及默认程序调用接口（`shell.open`），即形成高风险权限组合。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：在 macOS 闭源桌面应用中提取到的 Tauri 框架特征字符串](../assets/report_screenshots/p1_perm/bishopfox-com-c8a3376ed4_982878d7.png)

#### 阶段 2：渲染层外部内容加载与脚本注入

* **行为序列与强迫交互**：
  1. 用户使用基于 Tauri 的桌面应用（如报告案例中的 Markdown 编辑器）打开或预览外部不可信内容时，界面呈现为常规文档操作，不会弹出额外系统安全提示。
  2. 一旦前端渲染净化逻辑存在绕过盲区，外部输入即可在桌面 WebView 上下文中触发跨站脚本（XSS）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：桥接框架敏感接口与作用域探测

* **行为序列与强迫交互**：
  1. 在配置过宽的应用中，渲染层脚本可通过全局注入对象或模块接口访问 Tauri 暴露的本地能力，直接复用宿主进程既有权限上下文，无需额外申请系统隐私弹窗。
  2. 结合框架目录常量与异常返回路径信息，攻击面可进一步指向 macOS 下的可写应用支持目录（如 `/Users/<username>/Library/Application Support/<app-name>`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：权限链升级风险与安全加固方向

* **行为序列与强迫交互**：
  1. 当渲染层 XSS 与过宽的文件写入权限及 `shell.open` 默认处理器启动能力叠加时，前端注入风险可升级为本地任意代码执行，影响当前用户权限上下文。
  2. 研究结论强调，从 Electron 迁移至 Tauri 仅改变攻击机制而未消除风险，开发与安全团队需将配置最小权限审计、API 白名单收敛及跨平台 WebView 测试作为核心防线。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高危权限白名单配置模式（节选自报告匿名开源应用案例）**：

```json
"tauri": {
  "allowlist": {
    "all": true,
    "dialog": {
      "open": true,
      "save": true
    },
    "fs": {
      "all": true,
      "scope": ["$APP/*"]
    }
  }
}
```

* **配置风险与防御边界**：
  * 隐式宽授权隐患：在 `allowlist` 与 `fs` 节点设置 `"all": true` 会隐式放开 `fs.writeFile` 及 `shell.open` 等高危能力，即便目录被限定于 `$APP/*`，与默认程序打开接口组合仍可能突破沙箱预期。
  * 架构加固建议：优先审计全部平台对应的 `tauri.*.conf.*` / `Tauri.*.toml` 配置文件，禁用 `"all": true`，按最小权限原则收紧文件系统、Shell 与网络接口白名单，并保持 Tauri 框架与前端净化组件及时更新。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bishop Fox (2026-03-03) — Beyond Electron: Attacking Alternative Desktop Application Frameworks (Tauri)](https://bishopfox.com/blog/beyond-electron-attacking-alternative-desktop-application-frameworks)
