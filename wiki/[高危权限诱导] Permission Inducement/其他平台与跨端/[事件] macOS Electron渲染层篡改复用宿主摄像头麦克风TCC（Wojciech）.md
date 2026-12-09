# [事件] macOS Electron 渲染层篡改复用宿主摄像头麦克风 TCC（Wojciech）

* **攻击类型**：隐私控制绕过与权限复用（Defense Evasion / Collection）
* **活跃时间与地区**：2019-12-18 公开披露（演示样本签名时间为 2019-12-14） · 面向 macOS 平台已获隐私授权的 Electron 桌面客户端（如桌面通讯软件；验证环境为 Node 12.8.1 / Chrome 78.0.3904.126 / Electron 7.1.3） · 原文未披露野外感染量
* **涉事软件与样本**：研究者构建的加固验证应用 `VulnerableElectronApp.app`（标识符 `blog.wojciechregula.vulnerableelectronapp`，开启 Hardened Runtime，权限声明包含 `com.apple.security.device.camera` 与 `com.apple.security.device.audio-input`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：合法宿主应用预先获取系统隐私与钥匙串权限

* **行为序列与强迫交互**：
  1. 已开启 Hardened Runtime 且仅声明常规音视频权限的合法 Electron 桌面客户端在首次运行时向用户申请 macOS 摄像头 TCC 授权。
  2. 用户批准后，该宿主应用合法持有摄像头访问权限，并可读写自身在 macOS Keychain 中保存的敏感条目。
* **真实诱骗原话 / 界面文案**：

> **【macOS 原生 TCC 摄像头授权弹窗文案】**
> * `"“VulnerableElectronApp.app” would like to access the camera."`（“VulnerableElectronApp.app”想访问摄像头。）
> * `"This app needs access to the camera"`（此应用需要访问摄像头）

![阶段 1 实景（报告原图）：测试 Electron 客户端首次启动时弹出的 macOS 原生摄像头 TCC 授权提示框](../../assets/report_screenshots/p1_perm/wojciechregula-blog-f96dd2903e_c169a105.png)

![阶段 1 实景（报告原图）：获批摄像头授权后正常运行的宿主 Electron 界面，同时具备实时画面采集与 Keychain 密钥访问能力](../../assets/report_screenshots/p1_perm/wojciechregula-blog-f96dd2903e_cfa78484.png)

#### 阶段 2：修改应用包内未受运行期校验的前端渲染资源

* **行为序列与强迫交互**：
  1. 由于 Hardened Runtime 阻止直接通过环境变量向签名主程序注入动态库，本地攻击者转而定位应用包内部承载核心逻辑的 HTML、JavaScript 与 CSS 渲染资源文件。
  2. 攻击者直接向应用包内前端页面写入自定义代码或界面内容，规避对签名二进制本体的修改。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默复用宿主身份窃取音视频与钥匙串数据

* **行为序列与强迫交互**：
  1. 虽然篡改前端文件已导致应用包整体代码签名校验失败（密封资源无效），但被修改的 Electron 客户端仍可正常启动并加载植入逻辑。
  2. 植入代码借助合法宿主进程上下文，在不触发新增 TCC 授权弹窗的前提下直接调用摄像头等硬件权限、访问宿主对应的 Keychain 凭据，并可进一步扩展至原生模块加载或本地子进程执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：前端 HTML 资源被篡改注入“INJECTED!”后，应用仍正常启动并继续沿用原有摄像头与 Keychain 权限](../../assets/report_screenshots/p1_perm/wojciechregula-blog-f96dd2903e_69d3d28a.png)

---

### 真实样本静态逆向与代码对抗特征

* **代码签名与脚本逻辑脱节**：macOS Hardened Runtime 与权限声明（entitlements）主要约束已签名的 Mach-O 主可执行文件，而 Electron 应用的实际执行逻辑分散在动态读取的前端资源包中；当运行期缺乏对应用资源完整性的强制核验时，攻击者仅凭本地文件写权限即可借壳继承宿主既有的 TCC 与 Keychain 信任边界。
* **防护加固方向**：应用侧应将前端资产封装为 ASAR 归档并启用运行期完整性校验，同时严格限制应用安装目录的写权限，防止非授权进程篡改已获高危隐私授权的客户端内部文件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Wojciech Reguła (2019-12-18) — Abusing Electron Apps to Bypass macOS' Security Controls](https://wojciechregula.blog/post/abusing-electron-apps-to-bypass-macos-security-controls)
