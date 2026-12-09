# [事件] OBTS v6披露Electroniz3r滥用macOS Electron桌面应用继承既有TCC摄像头、麦克风与录屏隐私权限绕过机制

* **攻击类型**：macOS 隐私权限继承滥用（TCC Inheritance Abuse） / Electron 运行时调试注入绕过授权弹窗
* **活跃时间与地区**：2023 年（Objective by the Sea v6 演讲《ELECTRONizing macOS privacy》披露，作者 Wojciech Reguła，SecuRing） · 全球 macOS 终端（含 macOS Ventura 环境下未禁用调试接口或未开启完整运行时保护的 Electron 应用） · 定量指标：原文未披露在野具体感染数量或涉案金额
* **涉事软件与样本**：演示验证工具：`Electroniz3r`（开源研究工具）；演示及分析涉及的宿主桌面应用：`Visual Studio Code`（演示未授权访问用户桌面目录）、`Microsoft Teams`（演示未授权调用摄像头）、`Slack`（演示旧版本关闭 Library Validation 时的注入风险）；涉及系统机制与历史漏洞：`macOS TCC`（`~/Library/Application Support/com.apple.TCC` 用户级数据库与 `/Library/Application Support/com.apple.TCC` 全局数据库）、`SIP`、`Endpoint Security`（`ES_EVENT_TYPE_NOTIFY_EXEC`）；历史参考漏洞：`CVE-2020-10008`、`CVE-2021-1824`；无关联本地下载实样

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：低权限驻留并锁定已获用户 TCC 授权的 Electron 宿主

* **行为序列与强迫交互**：
  1. 低权限恶意程序落地 macOS 终端后，为避免直接申请高危隐私权限引发用户警觉，转为检索本机已安装的 Electron 桌面应用（如日常高频使用的代码编辑器与视频会议工具）。
  2. 此类主流应用因业务需要往往已在用户日常使用时由用户点击 `"OK"` 授予了摄像头、麦克风、屏幕录制或桌面文件夹访问等 TCC 权限；根据 macOS TCC 权限继承规律，第三方应用经用户明确同意获得的权限通常可被其子进程或同上下文代码继承（区别于仅限自身使用的 Apple 私有 TCC Entitlements）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：利用默认开启的调试参数或宽松签名策略接入宿主进程

* **行为序列与强迫交互**：
  1. Electron 应用本质上将嵌入式浏览器与拥有原生 OS API 桥接能力的运行时打包运行；虽然 macOS Ventura 引入的 App Protection 机制封堵了早期部分动态注入方式，但默认未封锁 Web Inspector API 的 Electron 应用仍允许通过 `--inspect` 等调试启动标志启动。
  2. 若部分应用或其历史版本未严格启用 Library Validation（如演示中的旧版 `Slack`）且未配置加固 Electron Fuses，攻击者亦可通过外部模块加载机制切入宿主进程空间。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：以可信宿主上下文零弹窗继承隐私资源权限

* **行为序列与强迫交互**：
  1. 借助 `Electroniz3r` 示范的技术路径接入宿主的调试或脚本执行上下文后，攻击代码以合法 Electron 宿主身份执行，直接继承宿主在 `TCC.db` 中既有授权。
  2. 全程不触发任何新的 macOS 隐私权限授权提示框，即可在用户毫无察觉的情况下读取桌面等受保护目录文件（如经 `Visual Studio Code`）或静默启用摄像头等隐私外设（如经 `MS Teams`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：端侧调试参数审计与 Electron Fuses 研发加固

* **行为序列与强迫交互**：
  1. 防御侧可通过 Endpoint Security 订阅 `ES_EVENT_TYPE_NOTIFY_EXEC` 事件，重点监控由非预期父进程发起且携带 `--inspect` 等调试参数的 Electron 应用启动行为并阻断。
  2. 桌面应用开发者应在发布构建中启用 Electron Fuses 禁用生产环境调试入口并保持 Library Validation 与 Hardened Runtime 开启，切断运行时注入链路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **TCC 权限继承边界差异**：研究梳理了 macOS 权限继承的判定机制——当应用依赖私有 TCC Entitlements 获得系统特权时，所获权限通常不向其生成的子进程传递；而由用户主动弹窗批准授予的 TCC 权限，则会被子进程继承，这使得集成 Node.js 与原生系统桥接能力的 Electron 应用成为低权限程序横向借权的理想宿主。
* **Endpoint Security 异常启动参数检测模式**：在防御遥测层面，可基于 `ES_EVENT_TYPE_NOTIFY_EXEC` 事件中记录的命令行上下文特征捕获潜在的调试端口开启与上下文接管行为：
```json
ES_EVENT_TYPE_NOTIFY_EXEC {
  "context": "<electron_app_path> --inspect=<debug_port>"
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ELECTRONizing macOS privacy - OBTS v6](https://objectivebythesea.org/v6/talks/OBTS_v6_wRegula.pdf)
