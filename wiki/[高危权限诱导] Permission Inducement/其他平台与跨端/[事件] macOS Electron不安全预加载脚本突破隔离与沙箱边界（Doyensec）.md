# [事件] macOS Electron 不安全预加载脚本突破隔离与沙箱边界（Doyensec）

* **攻击类型**：隔离绕过与本地代码执行（Defense Evasion / Execution）
* **活跃时间与地区**：2019-04-03 公开披露（源自 BlackHat Asia 2019 演讲；Wire App 于 2019-03-14 修复，Discord 于 2019 年初修复） · 跨平台影响 Windows、macOS 与 Linux · 涉事客户端 Discord 当时服务超过 2.5 亿游戏玩家
* **涉事软件与样本**：Electron 框架 `BrowserWindow` 预加载机制（`preload.js`）；披露代表案例为安全协作软件 Wire App（预加载文件 `web-view-preload.js`，导出全局 `winston` 日志对象）与聊天软件 Discord（预加载文件 `app/mainScreenPreload.js` 及 `app/discord_native/ipc.js`，导出 `DiscordNative.ipc` 接口）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：受隔离渲染层内获取前端脚本执行

* **行为序列与强迫交互**：
  1. 目标 Electron 桌面客户端虽按安全实践在 `BrowserWindow` 中禁用 `nodeIntegration` 以隔离网页与底层环境，但在加载外部内容或消息视图时仍可能存在跨站脚本（XSS）等前端注入面。
  2. 攻击者在受隔离渲染上下文（如内嵌 `<webview>` 或主界面视图）中获得非受信 JavaScript 执行能力，进而寻找应用层预加载脚本留下的特权桥接面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Electron 隔离环境下通过不安全预加载脚本将前端脚本注入升级为本地程序执行的攻击路径示意](../../assets/report_screenshots/p1_perm/blog-doyensec-com-71416c8d4c_dc06c2e6.png)

![阶段 1 实景（报告原图）：Wire App 桌面客户端通过禁用 nodeIntegration 的 BrowserWindow 嵌套 webview 承载消息界面的架构示意](../../assets/report_screenshots/p1_perm/blog-doyensec-com-71416c8d4c_8ce15f96.png)

#### 阶段 2：滥用预加载脚本暴露的高危对象或内部 IPC

* **行为序列与强迫交互**：
  1. **Wire App 案例**：预加载脚本 `web-view-preload.js` 将具备文件写入能力的 `winston` 日志实例直接暴露至全局作用域，致使渲染层非受信脚本可重写其文件传输配置与输出路径。
  2. **Discord 案例**：预加载脚本通过 `DiscordNative.ipc` 将 Electron 异步 IPC 发送能力无过滤暴露给渲染层，且未将应用业务通道与框架内部 `ELECTRON_` 通道隔离，允许渲染层向任意内部通道投递消息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：突破隔离边界实现文件篡改或本地执行

* **行为序列与强迫交互**：
  1. 在 Wire App 中，非受信脚本借篡改后的日志对象获得任意文件写入原语；在启用 macOS 应用沙箱授权的环境下虽受限于应用目录，但覆写应用内部关键文件仍存在触发本地代码执行的风险。
  2. 在 Discord 中，非受信脚本借未受控的内部 IPC 通道远程触发主进程加载并调用原生进程执行模块，在无需框架底层漏洞的情况下绕过渲染层隔离实现本地代码执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **四类不安全预加载根因**：Doyensec 将预加载风险归纳为四类——（1）向全局环境重新暴露 Node 原生对象（如 `process`、`Buffer`）导致隔离失效；（2）向渲染层导出含危险原语的业务函数或第三方对象（如可写文件句柄、开放式 IPC 包装器）；（3）即便启用 `sandbox`，预加载脚本仍可接触部分特权模块，不当泄露会辅助绕过沙箱；（4）未开启 `contextIsolation` 时，渲染层可通过原型链污染篡改预加载逻辑完整性。
* **架构级防御原则**：此类绕过独立于框架已知漏洞，本质为应用层信任边界泄露；加固核心是强制开启 `contextIsolation` 与 `sandbox`，禁止向渲染层直接导出原始 `ipcRenderer` 或可变系统对象，并对跨进程通道名称与参数执行严格白名单校验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Doyensec (2019-04-03) — Subverting Electron Apps via Insecure Preload](https://blog.doyensec.com/2019/04/03/subverting-electron-apps-via-insecure-preload.html)
