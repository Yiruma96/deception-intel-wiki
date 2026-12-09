# [事件] macOS Electron默认权限处理缺失致免弹窗调用音视频与录屏（Doyensec）

* **攻击类型**：端侧权限管理缺失与静默隐私采集（Electron 默认自动批准高危 Web API 权限）
* **活跃时间与地区**：2022-09-27（公开披露） · 全球桌面端 Electron 生态（含 macOS 等桌面平台，对比基准为 Chrome 98 及 WICG 标准） · 机制分析与安全审计研究，未披露具体实网发案量或涉案金额
* **涉事软件与样本**：Electron 框架默认 `Session` 权限审批机制（未配置自定义 `setPermissionRequestHandler` 时默认放行）；涉及高危 Web API 包括媒体采集与设备枚举（`media`、`desktopCapturer`、`navigator.mediaDevices.enumerateDevices()`）、文件系统访问（File System Access API）、剪贴板读取（`clipboard-read`）、桌面通知（`notifications`）、空闲检测（`idle-detection`）与本地字体访问（Local Font Access API）；关联安全静态检测工具 `ElectroNG`；无恶意样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：渲染层失陷与默认权限放行前提

* **行为序列与强迫交互**：
  1. 在标准 Chrome 浏览器中，站点请求摄像头等敏感权限会在左上角弹出包含 `Block` / `Allow` 按钮的常驻提示框，且自 Chrome 98 起需经用户主动交互手势才展示完整请求；但在 Electron 中，除非开发者显式实现自定义权限处理回调，否则框架默认自动批准全部 Web API 权限请求。
  2. 当 Electron 应用的渲染进程因不安全导航（如开放重定向、点击外部链接）或跨站脚本（XSS）受控后，即便应用配置了极为严格的 `webPreferences`，攻击者仍可直接利用默认放行机制静默调用多项隐私与安全敏感接口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Chrome 浏览器请求摄像头权限时弹出的标准用户确认框（对比 Electron 默认免弹窗自动放行机制）](../../../assets/report_screenshots/p1_perm/blog-doyensec-com-5b01496319_2c7c24f2.png)

#### 阶段 2：免弹窗音视频调用、粗粒度聚合与设备指纹枚举

* **行为序列与强迫交互**：
  1. **粗粒度媒体授权越界**：Electron 将摄像头、麦克风与屏幕录制合并归入单一 `"media"` 权限（不同于 Chrome 分别独立审批）。未设拦截回调时，渲染进程可直接访问摄像头与麦克风；即使部分应用在界面层提供独立的麦/摄开关，一旦渲染层受控，只要 `"media"` 权限放行，攻击者仍可调用全部媒体能力。屏幕录制则需主进程已通过 `desktopCapturer` 配置源，在本身支持录屏的应用中存在利用面。
  2. **拒权状态下的设备信息侧漏**：即便主进程配置了拒绝全部权限的处理器，渲染层调用 `navigator.mediaDevices.enumerateDevices()` 仍会返回完整媒体设备列表及可读标签（如 `"Default - MacBook Pro Microphone (Built-in)"`），而 Chrome 仅向已获授权来源暴露对应设备，导致 Electron 端侧面临设备指纹追踪风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Electron 渲染层在全拒绝权限回调下仍通过 navigator.mediaDevices.enumerateDevices() 枚举出本机麦克风名称的控制台截图](../../../assets/report_screenshots/p1_perm/blog-doyensec-com-5b01496319_2d834b37.png)

#### 阶段 3：无提示本地目录读取与敏感目录暴露

* **行为序列与强迫交互**：
  1. 在 File System Access API 实现上，Electron 禁止写入文件，但在用户选择文件或目录后始终授予读取权限。
  2. 与遵循 WICG 规范的 Chrome 不同，Electron 既不弹出访问范围二次确认提示，也不禁止用户选择根目录或含系统文件的敏感目录，导致用户在无权限范围感知的情况下可能向不可信页面暴露远超预期的本地文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Chrome 在用户选择目录后弹出的文件访问范围二次确认提示（对比 Electron 无提示且不限制系统敏感目录的行为）](../../../assets/report_screenshots/p1_perm/blog-doyensec-com-5b01496319_d36e06fd.png)

#### 阶段 4：剪贴板窃取、桌面通知诱骗与本地字体指纹收集

* **行为序列与强迫交互**：
  1. **剪贴板静默读取**：渲染层默认获授 `clipboard-read` 权限，Doyensec 验证在窗口 `load` 事件回调中即可在无需用户交互的情况下读取剪贴板内容，易造成口令等敏感信息泄露。
  2. **桌面通知与空闲监测**：默认放行的 `notifications` 权限可被用于推送桌面通知以提升钓鱼与社会工程成功率；`idle-detection` 则允许持续追踪用户空闲状态。
  3. **不可拦截的本地字体访问**：Local Font Access API 默认向渲染层开放且主进程根本不会收到权限请求回调，受控渲染层可恒定读取本机字体列表，用于跨会话指纹识别乃至推断用户所属企业或组织。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **默认拒绝加固范式**：Doyensec 指出安全 Electron 应用应在 `Session` 上显式配置默认拒绝的权限请求处理器，仅对经严格源（Origin）校验的业务白名单开放必要能力，并在重置或吊销权限前先将默认处理器置为 `null` 以强制重新触发审批：

```javascript
session.defaultSession.setPermissionRequestHandler(null);

ses.setPermissionRequestHandler((webContents, permission, callback) => {
  return callback(false);
});
```

* **需显式管控的权限标识与检测工具**：重点需在主进程显式拒绝或按源管控 `"media"`、`"clipboard-read"`、`"notifications"`、`"idle-detection"` 等权限标识；开发与安全团队可使用 SAST 工具 `ElectroNG` 自动化检测缺失权限加固配置的应用，同时警惕设备枚举与本地字体访问这两类无法仅靠常规请求回调完全阻断的侧信道面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Doyensec (2022-09-27) — Electron Web API Default Permissions](https://blog.doyensec.com/2022/09/27/electron-api-default-permissions.html)
